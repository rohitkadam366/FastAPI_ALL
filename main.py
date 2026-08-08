from fastapi import FastAPI, Depends, status, HTTPException
from pydantic import BaseModel
from database import Base, get_db, engine
from sqlalchemy.orm import Session
from models import Blog
from schema import *
from JWT_token import create_access_token
from typing import List
from security import hash_password, verify_password

from routers import blogs, users, login


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(login.router)
app.include_router(blogs.router)
app.include_router(users.router)




# @app.post('/user',response_model=schema.showUserCreate,status_code = status.HTTP_200_OK,tags=['Users'])
# def create_user(request:schema.UserCreate,db:Session=Depends(get_db)):
#     db_user = db.query(models.User).filter(models.User.email == request.email).first()
#     if db_user:
#         raise HTTPException(status_code=400,detail="Email Allready Exits")
    
#     db_user = models.User(id=request.id,name=request.name,email=request.email,password = hash_password(request.password))
#     db.add(db_user)
#     db.commit()
#     db.refresh(db_user)
#     db.close()

#     return db_user


# # Login user
# @app.post("/login")
# def login(request: schema.UserLogin, db: Session = Depends(get_db)):
#     db_user = db.query(models.User).filter(models.User.email == request.email).first()
#     if not db_user:
#         raise HTTPException(status_code=404, detail="User not found")
    
#     if not verify_password(request.password,db_user.password):
#         raise HTTPException(status_code=404, detail="User not found") 
    
#     access_token = create_access_token(data={"sub": request.email})  
#     return schema.Token(access_token=access_token, token_type="bearer")
    



#     # if not utils.verify_password(user.password, db_user.password):
#     #     raise HTTPException(status_code=401, detail="Invalid credentials")

    
