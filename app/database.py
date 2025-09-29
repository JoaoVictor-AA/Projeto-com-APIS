from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
# import psycopg2
# from time import sleep
# from psycopg2.extras import RealDictCursor
from .config import settings
SQLALCHEMY_URL = f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#
# while True:
#     try:
#         conn = psycopg2.connect(host='localhost', database='fastAPI', user='postgres',
#                                 password='password', cursor_factory=RealDictCursor)
#         cursor = conn.cursor()
#         print('Database connection was sucessfull.')
#         break
#     except Exception as error:
#         print('Connection to database failed.')
#         print('Error: ', error)
#         sleep(3)


engine = create_engine(SQLALCHEMY_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()