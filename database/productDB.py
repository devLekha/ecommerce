from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
import os
from dotenv import load_dotenv

load_dotenv()   

DB_SECRET_KEY = os.getenv("DB_SECRET_KEY")
Base = declarative_base()

DB_URL = f"postgresql://avnadmin:{DB_SECRET_KEY}@pg-22ed007b-lekhasaraf7-ca6a.h.aivencloud.com:10114/my_py_pro?sslmode=require"
  
engine =create_engine(DB_URL, echo=True)