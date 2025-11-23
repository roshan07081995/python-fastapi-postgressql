from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body


from random import randrange

import psycopg2
from psycopg2.extras import RealDictCursor
from time import time
from app.database import Base, engine, get_db, SessionLocal

from sqlalchemy.orm import Session
from app import models,schemas,utils

from .routers import post, user, auth, vote

from .config import settings

from fastapi.middleware.cors import CORSMiddleware

# print(settings.database_url)

# Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = [
    "https://www.google.com",

]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(vote.router)
app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": 'Hello World'}



