
from typing import List


from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import models, schema
from JWT_token import create_access_token
from OAuth2 import get_current_user



router = APIRouter()

@router.get("/",response_model=List[schema.showBlog], status_code=status.HTTP_200_OK,tags=['Blogs'])
def get_data(db:Session=Depends(get_db),current_user:models.User = Depends(get_current_user)):
    data_get = db.query(models.Blog).all()
    return data_get

# Interviewer:
# "Why are we passing current_user = Depends(get_current_user) when we never use current_user inside the function?"
# Best Answer
# We use it to protect the endpoint. Depends(get_current_user) ensures that FastAPI authenticates the request before executing the 
# endpoint. Even if the returned current_user object is not used inside the function, the dependency verifies the JWT, checks its 
# signature and expiration, and raises a 401 Unauthorized error if authentication fails. If we later need user-specific logic,
#  such as filtering blogs by owner or checking roles, we already have the authenticated user available.

# @router.get('/{id}',response_model=schema.showBlog,status_code = status.HTTP_200_OK,tags=['Blogs'])
# def read_data(id:int,db:Session=Depends(get_db),current_user:models.User = Depends(get_current_user)):
#     id_data= db.query(models.Blog).filter(models.Blog.id == id).first()
#     return id_data



@router.get("/{id}",response_model=schema.showBlog,status_code=status.HTTP_200_OK,tags=["Blogs"])
def read_data(id: int,db: Session = Depends(get_db),current_user: models.User = Depends(get_current_user)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if blog is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} not found"
        )

    return blog

# @router.post("/blog", response_model = schema.showBlog,status_code = status.HTTP_201_CREATED, tags=['Blogs'])
# def create(request:schema.Blog, db:Session = Depends(get_db)):
#     db_blog = models.Blog(id=request.id,name = request.name , city = request.city)
#     db.add(db_blog)
#     db.commit()
#     db.refresh(db_blog)
#     return request

@router.post('/blog',response_model=schema.showBlog,status_code=status.HTTP_201_CREATED,tags=['Blogs'])
def create_data(request: schema.Blog,db: Session = Depends(get_db)):
    existing_blog = (db.query(models.Blog).filter(models.Blog.id == request.id).first())

    if existing_blog:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Blog with id {request.id} already exists."
        )

    db_blog = models.Blog(
        id=request.id,
        name=request.name,
        city=request.city
    )

    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)

    return db_blog



@router.delete('/{id}',tags=['Blogs'])
def delete_data(id:int,db:Session=Depends(get_db),current_user:models.User = Depends(get_current_user)):
    id_data= db.query(models.Blog).filter(models.Blog.id == id).first()
    if not id_data: 
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail=f"Bolg of {id} not found.")
    db.delete(id_data)
    db.commit()
    return {"msg":"Data Delete {}"}


@router.put("/blog/{id}",status_code = status.HTTP_202_ACCEPTED,tags=['Blogs'])
def update_blog(id:int,request:schema.Blog, db:Session = Depends(get_db)):
    db_blog = db.query(models.Blog).filter(models.Blog.id ==id).first()
    if not db_blog:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail=f"Bolg of {id} not found.")
    db_blog.name = request.name
    db_blog.city = request.city

    db.commit()
    db.refresh(db_blog)
    return request





