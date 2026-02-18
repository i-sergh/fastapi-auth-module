
from fastapi import APIRouter, Depends, HTTPException, status, Form
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import Annotated
from datetime import timedelta

from auth.schemas.auth import Token
from auth.schemas.user import CreateUserRequestForm, User
from auth.crud.auth import authenticate_user, create_access_token,\
                            get_current_active_user
from auth.crud.user import create_user as crud_create_user
from database import get_async_session
from config import ACCESS_TOKEN_EXPIRE_MINUTES


router = APIRouter(
    prefix='/auth',
    tags=['Auth']
)


@router.post("/token")
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_async_session)]
)-> Token:
    user = await authenticate_user(db, form_data.username, form_data.password)
    if not user:
        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=access_token_expires
    )
    return Token(access_token=access_token,
                  token_type="bearer")


# logic should be in crud
@router.post("/register", status_code=status.HTTP_201_CREATED)
async def create_user (
    db:Annotated[Session, Depends(get_async_session)],
    create_user_request: Annotated[CreateUserRequestForm, Form()]):
    
    result = await crud_create_user(db=db, form=create_user_request)

    if not result: 
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail= f"username {create_user_request.username} already taken")

    return {"response": "OK"}

# Need to be in users?
@router.get("/users/test-me/")
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_active_user)]
    ):
    return current_user


@router.get("/users/me/test-items/")
async def read_own_items(
    current_user: Annotated[User, Depends(get_current_active_user)]
):
    return [{"item_id": "Foo", "owner": current_user.username}]