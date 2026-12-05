from fastapi import APIRouter
from api.routes import chat

api = APIRouter()

api.include_router(chat.router)

