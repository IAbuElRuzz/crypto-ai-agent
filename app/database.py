from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from db_base import Base  # Import Base from db_base.py
import os

DB_URL = os.getenv("DATABASE_URL")

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


Base.metadata.create_all(bind=engine)	

