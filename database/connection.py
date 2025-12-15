import os
from dotenv import load_dotenv
from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from models.events import Event
from models.users import User

load_dotenv()

async def init_db():
    DATABASE_URL = os.getenv("DATABASE_URL", "mongodb://localhost:27017/planner")
    
    client = AsyncIOMotorClient(DATABASE_URL)
    
    if "mongodb://" in DATABASE_URL:
        url_without_protocol = DATABASE_URL.replace("mongodb://", "")
        if "/" in url_without_protocol:
            db_name = url_without_protocol.split("/")[1].split("?")[0]
        else:
            db_name = "planner"
    else:
        db_name = "planner"
    
    if not db_name:
        db_name = "planner"
    
    database = client[db_name]
    
    await init_beanie(
        database=database,
        document_models=[Event, User]
    )