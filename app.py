from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def get():
    var = "Hello World"
    return (var)