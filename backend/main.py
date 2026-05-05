from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import routes

from db import engine
from models import Base
from dotenv import load_dotenv
load_dotenv()
app = FastAPI()

# 🔥 CREATE TABLES
Base.metadata.create_all(bind=engine)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes.router)