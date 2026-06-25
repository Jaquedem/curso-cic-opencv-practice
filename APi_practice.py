# API - APLICATION PROGRAM INTERFACE
# API - APPLICATION PROGRAMMING INTERFACE

from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def home():
    return "Hola API"