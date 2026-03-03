from fastapi import FastAPI, APIRouter
import os
base_router = APIRouter(
    prefix="/api/v1",
    tags=["/api/v1"]
)
@base_router.get("/")
def welcome():
    App_NAME = os.getenv("APP_NAME")
    APP_VERSION = os.getenv("APP_VERSION")
    return {"message": f"Welcome to {App_NAME} version {APP_VERSION}!"}

    


