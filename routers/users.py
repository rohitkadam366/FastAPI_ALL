from fastapi import FastAPI,Depends,status,HTTPException,APIRouter
from pydantic import BaseModel
from database import get_db
import models, schema
from typing import List
from security import hash_password,verify_password
from JWT_token import create_access_token
from sqlalchemy.orm import Session


router = APIRouter()


@router.post('/user',response_model=schema.showUserCreate,status_code = status.HTTP_201_CREATED,tags=['Users'])
def create_user(request:schema.UserCreate,db:Session=Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == request.email).first()
    if db_user:
        raise HTTPException(status_code=400,detail="Email Allready Exits")
    
    db_user = models.User(id=request.id,name=request.name,email=request.email,password = hash_password(request.password))
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    db.close()

    return db_user


@router.get("/user/{id}",response_model=schema.showUserCreate,status_code=status.HTTP_200_OK,tags=["Users"])
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {id} not found"
        )
    return user





# Login user
@router.post("/login")
def login(request: schema.UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == request.email).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if not verify_password(request.password,db_user.password):
        raise HTTPException(status_code=404, detail="User not found") 
    
    access_token = create_access_token(data={"sub": request.email})  
    return schema.Token(access_token=access_token, token_type="bearer")
    



    # if not utils.verify_password(user.password, db_user.password):
    #     raise HTTPException(status_code=401, detail="Invalid credentials")

    
