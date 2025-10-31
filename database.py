from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="sqlite:///./general_db.db"
engine=create_engine(db_url)
session = sessionmaker(autocommit= False, autoflush=False, bind=engine)