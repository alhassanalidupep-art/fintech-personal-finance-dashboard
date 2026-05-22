from motor.motor_asyncio import AsyncClient, AsyncDatabase
from config import settings

class Database:
    client: AsyncClient = None
    db: AsyncDatabase = None

db = Database()

async def connect_to_mongo():
    """Connect to MongoDB"""
    db.client = AsyncClient(settings.mongodb_url)
    db.db = db.client.get_database()
    print("Connected to MongoDB")

async def close_mongo_connection():
    """Close MongoDB connection"""
    if db.client:
        db.client.close()
        print("Closed MongoDB connection")

def get_database() -> AsyncDatabase:
    """Get database instance"""
    return db.db
