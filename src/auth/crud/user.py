from sqlalchemy import Select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from auth.schemas.user import UserInDB, CreateUserRequestForm
from auth.models.users import Users
from auth.crud import pwd_context


async def get_user(db:Session, username:str) -> UserInDB|None:  

    sql = Select(Users).where(Users.username == username)
    user = (await db.execute(sql)).scalars().first()
    
    if not user:
        return None 
    
    user_dict = user.__dict__
    if user_dict:
        return UserInDB(**user_dict)
    

async def create_user(db:Session, form:CreateUserRequestForm):
    create_user_model = Users(username=form.username,
                              full_name=form.fullname,
                              email=form.email,
                              hashed_password=pwd_context.hash(form.password),
                              )
    try:    
        db.add(create_user_model)
        await db.commit()
        return True
    except IntegrityError:
        await db.rollback()
        return False