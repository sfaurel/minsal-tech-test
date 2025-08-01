from beanie import init_beanie
from app.models.user import User
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/minsal")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "minsal")


async def init_db():
    client = AsyncIOMotorClient(MONGO_URI)
    await init_beanie(database=client[MONGO_DB_NAME], document_models=[User])
    return client
