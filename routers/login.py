from fastapi import APIRouter, Depends, HTTPException, status
import schema
import database
import models
import security
import JWT_token
from sqlalchemy.orm import Session


router = APIRouter(tags=["Authentication"])


from fastapi.security import OAuth2PasswordRequestForm

@router.post("/login", response_model=schema.Token)
def login(request: OAuth2PasswordRequestForm = Depends(),db: Session = Depends(database.get_db)):
    user = db.query(models.User).filter(
        models.User.email == request.username
    ).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not security.verify_password(request.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid password")

    access_token = JWT_token.create_access_token(
        data={"sub": user.email}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }



# @router.post("/login")
# def login(request: schema.UserLogin, db: Session = Depends(database.get_db)):
#     user = db.query(models.User).filter(models.User.email == request.email).first()
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
    
#     #verify password
#     if not security.verify_password(request.password ,user.password):
#         raise HTTPException(status_code=404, detail="Password Not Match")
    
#     access_token = JWT_token.create_access_token(data={"sub": user.email})

#     return schema.Token(access_token=access_token, token_type="bearer")
    