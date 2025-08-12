from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from typing import List, Optional, Dict, Any
import os
import logging

logger = logging.getLogger(__name__)

class Database:
    client: AsyncIOMotorClient = None
    db = None

db = Database()

async def get_database() -> AsyncIOMotorClient:
    return db.db

async def connect_to_mongo():
    """Create database connection"""
    try:
        mongo_url = os.environ['MONGO_URL']
        db.client = AsyncIOMotorClient(mongo_url)
        db.db = db.client[os.environ['DB_NAME']]
        logger.info("Connected to MongoDB")
    except Exception as e:
        logger.error(f"Error connecting to MongoDB: {e}")
        raise

async def close_mongo_connection():
    """Close database connection"""
    if db.client:
        db.client.close()
        logger.info("Disconnected from MongoDB")

# Database operations
class BaseRepository:
    def __init__(self, collection_name: str):
        self.collection_name = collection_name
    
    @property
    def collection(self):
        return db.db[self.collection_name]
    
    async def create(self, document: dict) -> str:
        """Create a new document"""
        result = await self.collection.insert_one(document)
        return str(result.inserted_id)
    
    async def get_by_id(self, id: str) -> Optional[dict]:
        """Get document by ID"""
        if not ObjectId.is_valid(id):
            return None
        return await self.collection.find_one({"_id": ObjectId(id)})
    
    async def get_all(self, filter_dict: dict = None, skip: int = 0, limit: int = 100) -> List[dict]:
        """Get all documents with optional filtering and pagination"""
        filter_dict = filter_dict or {}
        cursor = self.collection.find(filter_dict).skip(skip).limit(limit)
        return await cursor.to_list(length=limit)
    
    async def update(self, id: str, update_dict: dict) -> bool:
        """Update document by ID"""
        if not ObjectId.is_valid(id):
            return False
        result = await self.collection.update_one(
            {"_id": ObjectId(id)}, 
            {"$set": update_dict}
        )
        return result.modified_count > 0
    
    async def delete(self, id: str) -> bool:
        """Delete document by ID"""
        if not ObjectId.is_valid(id):
            return False
        result = await self.collection.delete_one({"_id": ObjectId(id)})
        return result.deleted_count > 0
    
    async def count(self, filter_dict: dict = None) -> int:
        """Count documents"""
        filter_dict = filter_dict or {}
        return await self.collection.count_documents(filter_dict)

# Repository instances
projects_repo = BaseRepository("projects")
templates_repo = BaseRepository("templates")
contacts_repo = BaseRepository("contacts")
orders_repo = BaseRepository("orders")
admin_repo = BaseRepository("admin_settings")