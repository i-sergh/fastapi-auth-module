from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone
from typing import Annotated
import jwt
from jwt.exceptions import InvalidTokenError

from auth.schemas.auth import TokenData
from auth.schemas.user import User
from auth.crud.user import get_user
from auth.crud import pwd_context
from database import get_async_session
from config import SECRET_KEY, ALGORITHM





oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token", auto_error=False)


def verify_password(plain_password:str, hashed_password:str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)




async def authenticate_user(db:Session, username:str, password:str):
    user = await get_user(db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user


def create_access_token(data:dict,
                          expires_delta: timedelta = timedelta(minutes=15)):
    
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + expires_delta
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


async def get_current_user(
        db:Annotated[Session, Depends(get_async_session)],
        token: Annotated[str, Depends(oauth2_scheme)]
        ):
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        username = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except InvalidTokenError as e:

        raise credentials_exception
    
    user =await get_user(db=db, username=token_data.username)
    if user is None:
        raise credentials_exception
    return user


async def get_current_active_user(
        db:Annotated[Session, Depends(get_async_session)],
        current_user: Annotated[User | HTTPException, Depends(get_current_user)],
)-> User:
    
    if current_user.disabled:
        return HTTPException(status_code=400, detail="Inactive user")
    return current_user

#####
# for pages with no requirements to sequrity  
#####
async def get_current_user_not_necessary(
        db:Annotated[Session, Depends(get_async_session)],
        token: Annotated[str, Depends(oauth2_scheme)]
):
    if token:
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            
            username = payload.get("sub")
            if username is None:
                return None
            token_data = TokenData(username=username)
        except InvalidTokenError as e:
            print(e)
            return None
    
        user =await get_user(db=db, username=token_data.username)
        if user is None:
            return None
        return user
    
    return None


async def get_current_active_user_not_necessary(
        db:Annotated[Session, Depends(get_async_session)],
        current_user: Annotated[User | None, Depends(get_current_user_not_necessary)],
)->User|None:
    if not current_user:
        return None
    if current_user.disabled:
        return None
    return current_user