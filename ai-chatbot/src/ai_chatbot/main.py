from fastapi import FastAPI
from api.router import api


app = FastAPI()
app.include_router(api)



@app.get('/')
def root(): 
    return {
        'message' : 'this is AI chatbot server'
    }

@app.get('/health')
def health_check():
    return { 
        'status' : 200, 
        'message' : 'server is healthy'
    }