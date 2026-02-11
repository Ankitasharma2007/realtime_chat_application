from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os
load_dotenv()
url = os.getenv("MONGO_URI")

client = AsyncIOMotorClient(url)
db = client.chat_db

