from pydantic import BaseModel
from typing import Optional

class Blog(BaseModel):
    id:int
    name:str
    city : str
    class Config:
        from_attributes  = True


class UserCreate(BaseModel):
    id:int
    name:str
    email:str
    password:str
    class Config:
        from_attributes  = True


class showUserCreate(BaseModel):
    id:int
    name:str
    email:str
    class Config:
        from_attributes  = True

class showBlog(BaseModel):
    id:int
    name:str
    # owner : showUserCreate
    owner: Optional[showUserCreate] = None  # 👈 allow None for owner
    class Config:
        from_attributes  = True

class UserLogin(BaseModel):
    email:str
    password:str
    class Config:
        from_attributes = True



class Token(BaseModel):
    access_token: str
    token_type: str


# class TokenData(BaseModel):
#     username: Optional[str]=None

class TokenData(BaseModel):
    email: Optional[str] = None



