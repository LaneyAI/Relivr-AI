# app/main.py
from fastapi import FastAPI
from . routes import auth_router, images_router

# Initialize FastAPI app
app = FastAPI(title="Photo Book")

# Include routers
app.include_router(auth_router)
app.include_router(images_router)
