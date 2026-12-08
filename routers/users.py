from fastapi import APIRouter
from pydantic import BaseModel 
from database.productDB import engine
import hashlib
from sqlalchemy import text
import os
import jwt
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()       
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))


router = APIRouter()

class User(BaseModel):
    name: str
    email: str
    contact: str
    password: str

class Credentials(BaseModel):
        email: str
        password: str

def hash_password(password: str):
    # This field will be used to store the hashed password in the database
    return hashlib.sha256(password.encode()).hexdigest()

@router.post("/register")
def register(user: User):
    # Function to handle user registration
    # This function would typically handle the logic for registering a new user,
    # such as validating input data, creating a new user record in the database  
    hashed_password = hash_password(user.password)  # Hash the password for security 
    try:
        with engine.begin() as conn:
            conn.execute(text('''
                INSERT INTO users (name, email, contact, hash) VALUES (:name, :email, :contact, :hash)
            '''), {"name": user.name, "email": user.email, "contact": user.contact, "hash": hashed_password})
        return {"message": "User registered successfully."}
    except Exception as e:
        return {"message": "Error occurred while registering user.", "error": str(e)}

@router.post("/login")
def login(credentials: Credentials):
    # Function to handle user login
    # password_hash = hash_password(credentials.password)  # Hash the provided password for comparison
    try:
        with engine.begin() as conn:
            result = conn.execute(text('''
                SELECT * FROM users WHERE email = :email AND hash = :hash
            '''), {"email": credentials.email, "hash": hash_password(credentials.password)})
            user = result.fetchone() 
        # return {"message": "Login successful.", "user": dict(user._mapping)} 
        if user:
            # Generate JWT token for the authenticated user
            access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
            expire = datetime.now() + access_token_expires
            to_encode = {"sub": user.email, "exp": expire}
            encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
            return {"access_token": encoded_jwt, "token_type": "bearer"}
        else:
            return {"message": "Invalid email or password."}
    except Exception as e:
        return {"message": "Error occurred while logging in.", "error": str(e)} 
     

@router.get("/users")
def get_users():    
    # Function to retrieve all users
    # This function would typically handle the logic for fetching user records from the database
    try:
        with engine.begin() as conn:
            result = conn.execute(text('''SELECT * FROM users'''))
            rows = result.fetchall()
        return {"users": [dict(row._mapping) for row in rows]}
    except Exception as e:
        return {"message": "Error occurred while retrieving users.", "error": str(e)}   