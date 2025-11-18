from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
client = AsyncIOMotorClient(MONGO_URI)
db = client["aiwithdhruv"]
dhruv_data = db["aiwithhdruv_coll"]

app = FastAPI()

class aiwithdhruvdata(BaseModel):
    name: str
    phone:int
    city: str
    course: str

@app.post("/aiwithdhruv/insert")
async def dhruv_data_insert_helper(data:aiwithdhruvdata):
    result = await dhruv_data.insert_one(data.dict())
    return str(result.inserted_id)