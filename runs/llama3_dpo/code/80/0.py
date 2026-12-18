from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from fastapi.responses import HTMLResponse
from fastapi.responses import RedirectResponse
from fastapi.responses import PlainTextResponse
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.responses import StreamingResponse
from fastapi.responses import FileBufferedResponse
from fastapi.responses import UJSONResponse
from fastapi.responses import RedirectResponse
from fastapi.responses import HTMLResponse
from fastapi.responses import PlainTextResponse
from fastapi.staticfiles import StaticFiles
import json
import uvicorn
import os
import requests

# Define the application
app = FastAPI()

# Define a Pydantic model for the user
class User(BaseModel):
    username: str
    password: str

# Define the index function (GET request)
@app.get("/")
async def index():
    return {"message": "Welcome to the home page"}

# Define the login function (GET request)
@app.get("/login")
async def login():
    return {"message": "Please login using the form below"}

# Define the do_login function (POST request)
@app.post("/login")
async def do_login(user: User):
    # Validate the user input
    if not user.username or not user.password:
        raise HTTPException(status_code=400, detail="Username and password are required")
    # Simulate a database query to authenticate the user
    # Replace this with your actual authentication logic
    if user.username == "admin" and user.password == "password":
        return {"message": "Login successful"}
    else:
        raise HTTPException(status_code=401, detail="Invalid username or password")

# Define the user_page function (GET request)
@app.get("/user")
async def user_page():
    return {"message": "Welcome to the user page"}

# Define the admin_page function (GET request)
@app.get("/admin")
async def admin_page():
    return {"message": "Welcome to the admin page"}
