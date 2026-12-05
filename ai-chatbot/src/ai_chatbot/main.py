from fastapi import FastAPI


app = FastAPI()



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