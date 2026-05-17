
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from datetime import datetime
import os
 
MONGO_URI = os.environ.get("MONGO_URI", "mongodb+srv://hospital_admin:asimaA%2A1@cluster0.06wzuek.mongodb.net/?appName=Cluster0")
DB_NAME = "medical_imaging_ai"
 
client = None
db = None
 
async def get_db():
    global client, db
    if db is None:
        client = AsyncIOMotorClient(MONGO_URI)
        db = client[DB_NAME]
    return db
 
async def save_report(report_data: dict) -> str:
    """Save diagnosis report to MongoDB, return inserted ID"""
    database = await get_db()
    collection = database["reports"]
 
    doc = {
        **report_data,
        "created_at": datetime.utcnow().isoformat(),
    }
 
    result = await collection.insert_one(doc)
    return str(result.inserted_id)
 
async def get_all_reports() -> list:
    """Retrieve all reports, newest first"""
    database = await get_db()
    collection = database["reports"]
 
    cursor = collection.find({}).sort("created_at", -1).limit(50)
    reports = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        reports.append(doc)
    return reports
 
async def get_report_by_id(report_id: str) -> dict | None:
    """Get a single report by MongoDB ObjectId"""
    database = await get_db()
    collection = database["reports"]
 
    try:
        doc = await collection.find_one({"_id": ObjectId(report_id)})
        if doc:
            doc["_id"] = str(doc["_id"])
        return doc
    except Exception:
        return None