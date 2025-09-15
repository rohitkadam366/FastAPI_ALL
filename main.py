from fastapi import FastAPI,Depends,status,HTTPException
from pydantic import BaseModel
from database import Base,get_db,engine
from sqlalchemy.orm import Session
from models import Blog
import schema,models
from JWT_token import create_access_token
from typing import List
from security import hash_password,verify_password
from JWT_token import create_access_token



app=FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/",response_model=List[schema.showBlog], status_code=status.HTTP_200_OK,tags=['Blogs'])
def get_data(db:Session=Depends(get_db)):
    data_get = db.query(models.Blog).all()
    return data_get

@app.get('/{id}',response_model=schema.showBlog,status_code = status.HTTP_200_OK,tags=['Blogs'])
def read_data(id:int,db:Session=Depends(get_db)):
    id_data= db.query(models.Blog).filter(models.Blog.id == id).first()
    return id_data

@app.post("/blog", response_model = schema.showBlog,tags=['Blogs'])
def create(request:schema.Blog, db:Session = Depends(get_db)):
    db_blog = models.Blog(id=request.id,name = request.name , city = request.city)
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return request


@app.delete('/{id}',tags=['Blogs'])
def delete_data(id:int,db:Session=Depends(get_db)):
    id_data= db.query(models.Blog).filter(models.Blog.id == id).first()
    if not id_data: 
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail=f"Bolg of {id} not found.")
    db.delete(id_data)
    db.commit()
    return {"msg":"Data Delete {}"}


@app.put("/blog/{id}",status_code = status.HTTP_200_OK,tags=['Blogs'])
def update_blog(id:int,request:schema.Blog, db:Session = Depends(get_db)):
    db_blog = db.query(models.Blog).filter(models.Blog.id ==id).first()
    if not db_blog:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail=f"Bolg of {id} not found.")
    db_blog.name = request.name
    db_blog.city = request.city

    db.commit()
    db.refresh(db_blog)
    db.close()
    return request


@app.post('/user',response_model=schema.showUserCreate,status_code = status.HTTP_200_OK,tags=['Users'])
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


# Login user
@app.post("/login")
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

    
