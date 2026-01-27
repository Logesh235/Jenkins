from fastapi import FastAPI

app = FastAPI()

@app.get('/app')
def listen():
    return ("Hello World, this is Logesh")