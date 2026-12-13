from pathlib import Path

from dbs.db_session import engine, session
from schemas import user

from fastapi import FastAPI
import uvicorn

from api.router import api


app = FastAPI()
db = session()


user.Base.metadata.create_all(bind=engine)
app.include_router(api)



@app.get('/')
def root(): 
    return {
        'message' : 'this is AI chatbot server'
    }

@app.post('/register')
def register_user(data):
    # extract the data from var
    email = data.get('email')
    password = data.get('password')
    name = 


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