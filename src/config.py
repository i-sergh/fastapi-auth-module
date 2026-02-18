from dotenv import load_dotenv 
import os

load_dotenv( override=True)

#BASE_URL = os.environ.get('BASE_URL')

PG_USER = os.environ.get('PG_USER')
PG_PASS = os.environ.get('PG_PASS')
PG_HOST = os.environ.get('PG_HOST')
PG_PORT = os.environ.get('PG_PORT')
PG_NAME = os.environ.get('PG_NAME')
PG_TEST_NAME = os.environ.get('PG_TEST_NAME')
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.environ.get('ACCESS_TOKEN_EXPIRE_MINUTES'))
SECRET_KEY = os.environ.get('SECRET_KEY')
ALGORITHM = os.environ.get('ALGORITHM')