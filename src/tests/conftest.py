import pytest_asyncio
from datetime import datetime, timezone, timedelta

from sqlalchemy import Delete, Insert
from sqlalchemy.orm import DeclarativeMeta, declarative_base
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.exc import IntegrityError
from typing import AsyncGenerator
import jwt

from auth.models.users import Users
from auth.crud import pwd_context
from config import PG_HOST, PG_PORT, PG_USER, PG_PASS, PG_TEST_NAME, ALGORITHM, SECRET_KEY


DATABASE_URL = f'postgresql+asyncpg://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_TEST_NAME}'

Base: DeclarativeMeta = declarative_base()

engine = create_async_engine(DATABASE_URL)
async_session_maker = async_sessionmaker(engine, 
                                        class_=AsyncSession,
                                        expire_on_commit=False,)


async def sub_async_session_macker():
    async with async_session_maker() as session:      
        yield session


@pytest_asyncio.fixture(scope="function")
async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    session = sub_async_session_macker().__anext__()
    return await session


@pytest_asyncio.fixture
async def db_clear_auth_users(get_async_session):
    yield
    
    from auth.models.users import Users
    
    async with get_async_session as db:
        stmt = Delete(Users)  
        
        await db.execute(stmt)
        await db.commit()


@pytest_asyncio.fixture
async def db_create_some_users(get_async_session):

    superpassword = pwd_context.hash("testpassword")
    users_values = [ {"username": f"TestName{i}",
                       "full_name":f"Test Name the {i}",
                       "email":f"email{i}@test.test",
                       "hashed_password":superpassword,
                        }
                        for i in range(10)]
    
    db = get_async_session
     
    stmt = Insert(Users).values(users_values)
    try:    
        await db.execute(stmt)
        await db.commit()
        return users_values
    except IntegrityError as e:
        await db.rollback()
        raise e
    

@pytest_asyncio.fixture
async def tocken_all_users_online(db_create_some_users,
                                  db_clear_auth_users):
    
    users_values = db_create_some_users
    delta_seconds = 15
    expires_delta = timedelta(seconds=delta_seconds)
    tockens = []
    for user_val in users_values:
        to_encode = {"sub": user_val["username"]}
        expire = datetime.now(timezone.utc) + expires_delta
        to_encode.update({"exp": expire})
    
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        tockens.append(encoded_jwt)

    return tockens, users_values
