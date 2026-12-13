from pathlib import Path

from dbs.db_session import engine, session
from schemas import user

from fastapi import FastAPI
import uvicorn

from api.router import api

from classes.user_types import User, LoginUser
from pwdlib import PasswordHash



app = FastAPI()
db = session()
password_hash = PasswordHash.recommended()


user.Base.metadata.create_all(bind=engine)
app.include_router(api)


db_user = user.User


@app.get('/')
def root(): 
    return {
        'message' : 'this is AI chatbot server'
    }

@app.post('/register')
async def register_user(data : User):
    # extract the data from var
    email = data.email
    password = data.password
    name = data.name


    # validate the data 
    if not email or not password or not name:
        raise ValueError("All fields are required")

    # TODO: Add more validation as needed

    # check if the user already exists
    check_user = db.query(db_user).filter(db_user.email == email).first()

    if check_user: 
        raise ValueError("User already exists")

    # hash the password 
    hash_password = password_hash.hash(password)

    # create a new user
    new_user = db_user(
        name=name,
        email=email,
        password_hash=hash_password
    )
    
    # add the new user to the database  
    db.add(new_user)
    db.commit()

    # return a success message
    return {
        'status' : 201,
        'message' : 'User registered successfully'
    }


@app.post('/login')
async def login_user(data : LoginUser): 
     # validate data 
     email = data.email
     password = data.password

     if not email or not password: 
         raise ValueError(' all fields required ')

     # check if acc exists 
     check_user : User = db.query(db_user).filter(db_user.email == email ) 

     if not check_user: 
         raise ValueError('wrong email or password ')

     # validate the pass 
     check_pass = password_hash.verify(password, check_user.password)

     if not check_user: 
         raise ValueError('wrong email or passwrod ')
     
     return { 
         'status' : 200,
        'message' : ' user logged in success',
        'data' : check_user
    }

@app.get('/health')
def health_check():
    return { 
        'status' : 200, 
        'message' : 'server is healthy'
    }


def dev() -> None:
    """Run the FastAPI development server with hot reload."""
    src_dir = str(Path(__file__).resolve().parent.parent)
    uvicorn.run(
        "ai_chatbot.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        reload_dirs=[src_dir],
    )


def start() -> None:
    """Run the FastAPI server."""
    uvicorn.run("ai_chatbot.main:app", host="0.0.0.0", port=8000)