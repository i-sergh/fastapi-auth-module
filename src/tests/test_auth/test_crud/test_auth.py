import pytest
from datetime import timedelta


from auth.crud.auth import (verify_password, 
                            authenticate_user, 
                            create_access_token,
                            get_current_user,
                            get_current_active_user)
from auth.crud import pwd_context



# i need to configure logger T_T
def lprint(obj):
     with open("file.log", "a+") as f:
            f.write(str(obj) + "\n")


def test_verify_password():

    testpass = "testpass"
    hashedpass = pwd_context.hash(testpass)

    result = verify_password(testpass, hashedpass)
    
    assert result
    
    result = verify_password("randompass", hashedpass)

    assert result is False


class TestAuthenticateUserCRUD:
    
    @pytest.mark.asyncio
    async def test_authenticate_user(self, 
                                     get_async_session,
                                     db_create_some_users,
                                     db_clear_auth_users):
        db = get_async_session
        users_values = db_create_some_users
        testpassword = "testpassword"
        result = await authenticate_user(db=db,
                                         username=users_values[0]["username"],
                                         password="testpassword")

        assert result 

    @pytest.mark.asyncio
    async def test_try_authenticate_user_incorrect_pass(self,
                                                        get_async_session,
                                                        db_create_some_users,
                                                        db_clear_auth_users):
        db = get_async_session
        users_values = db_create_some_users
        result = await authenticate_user(db=db,
                                         username=users_values[0]["username"],
                                         password="wrongpassword")
        assert result is False

    @pytest.mark.asyncio
    async def test_try_authenticate_non_user(self,
                                            get_async_session,
                                            db_create_some_users,
                                            db_clear_auth_users):
        db = get_async_session
        users_values = db_create_some_users 
        result = await authenticate_user(db=db,
                                         username="non_user",
                                         password="testpassword")
        assert result is False 

# 

def test_create_access_token():
    data = {"sub": "username"}
    ACCESS_TOKEN_EXPIRE_SECONDS = 15
    access_token_expires = timedelta(seconds=ACCESS_TOKEN_EXPIRE_SECONDS)
    tocken = create_access_token(data=data, expires_delta=access_token_expires)

    assert tocken


class TestGetCurrentUserCRUD:
     
    @pytest.mark.asyncio
    async def test_get_current_user(self,
                                     get_async_session,
                                     tocken_all_users_online):
          db = get_async_session
          tockens, users_values = tocken_all_users_online
        
          user = await get_current_user(db=db, token=tockens[0])

          assert user
          assert user.username == users_values[0]["username"]


class TestGetCurrentActiveUserCRUD:
     
    @pytest.mark.asyncio
    async def test_get_current_active_user(self,
                                            get_async_session,
                                            tocken_all_users_online):
        
        db = get_async_session
        tockens, users_values = tocken_all_users_online
        
        user = await get_current_user(db=db, token=tockens[0])

        result = await get_current_active_user(db=db, current_user=user)

        assert result
        assert result.username == users_values[0]["username"]

          