import pytest 
from sqlalchemy import Select

from auth.crud.user import create_user, get_user
from auth.crud import pwd_context
from auth.schemas.user import CreateUserRequestForm
from auth.models.users import Users


class TestCreateUserCRUD:

    @pytest.mark.asyncio
    async def test_create_user(self,
                               get_async_session,
                               db_clear_auth_users):
        
        form = CreateUserRequestForm(username="testuser",
                                     password="testpass",
                                     email="test@test.test",
                                     fullname="Test Mc Tester")

        db = get_async_session

        result = await create_user(db=db, form=form)

        assert result

        stmt = Select(Users)

        # Should be only one result!
        result = (await db.execute(stmt)).scalars().all()

        assert result
        assert len(result) == 1
        assert result[0].username == form.username
        assert result[0].hashed_password != form.password
        assert result[0].hashed_password is not None        
        assert len(result[0].hashed_password) > 0 
        assert result[0].email == form.email
        assert result[0].full_name == form.fullname # should i fix this ? 
        assert result[0].disabled is False

    @pytest.mark.asyncio
    async def test_create_same_user(self,
                                    get_async_session,
                                    db_clear_auth_users):

        db = get_async_session

        form = CreateUserRequestForm(username="testuser",
                                     password="testpass",
                                     email="test@test.test",
                                     fullname="Test Mc Tester")


        result = await create_user(db=db, form=form)

        assert result

        result = await create_user(db=db, form=form)

        assert result is False

    @pytest.mark.asyncio
    async def test_try_create_users_with_same_emails(self,
                                                     get_async_session,
                                                     db_clear_auth_users):
        db = get_async_session

        form = CreateUserRequestForm(username="testuser",
                                     password="testpass",
                                     email="test@test.test",
                                     fullname="Test Mc Tester")

        result = await create_user(db=db, form=form)

        assert result
        
        form.username = "testuser2"

        result = await create_user(db=db, form=form)
        
        assert result is False


class TestGetUserCRUD:
     
    @pytest.mark.asyncio
    async def test_get_user(self, 
                            get_async_session,
                            db_create_some_users,
                            db_clear_auth_users):
         
        db = get_async_session
        users_values = db_create_some_users
          
        result = await get_user(db=db, username=users_values[0]["username"])

        assert result
        assert result.username == users_values[0]["username"]
        assert result.full_name == users_values[0]["full_name"]
        assert result.email == users_values[0]["email"]
        assert result.hashed_password == users_values[0]["hashed_password"]

        result = await get_user(db=db, username=users_values[-1]["username"])

        assert result
        assert result.username == users_values[-1]["username"]
        assert result.full_name == users_values[-1]["full_name"]
        assert result.email == users_values[-1]["email"]
        assert result.hashed_password == users_values[-1]["hashed_password"]

    @pytest.mark.asyncio    
    async def test_try_to_get_none_user(self,
                                        get_async_session):
         
         db = get_async_session
         result = await get_user(db=db, username="No_Name")

         assert result is None