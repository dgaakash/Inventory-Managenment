from pymongo import MongoClient
from config import *
from logger import logger
from datetime import datetime

class InventoryDB:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DB_NAME]
        self.col = self.db[COLLECTION_NAME]
        logger.info("MongoDB Connected")

    def add_product(self, data):
        data["created_at"] = datetime.now()
        self.col.insert_one(data)
        logger.info(f"Product Added: {data['name']}")

    def get_all(self):
        return list(self.col.find())

    def delete_product(self, pid):
        self.col.delete_one({"product_id": pid})
        logger.warning(f"Product Deleted: {pid}")

    def update_product(self, pid, data):
        self.col.update_one({"product_id": pid}, {"$set": data})
        logger.info(f"Product Updated: {pid}")

    def search(self, keyword):
        return list(self.col.find({
            "$or": [
                {"name": {"$regex": keyword, "$options": "i"}},
                {"product_id": {"$regex": keyword, "$options": "i"}}
            ]
        }))

    def get_low_stock(self):
        return list(self.col.find({
            "$expr": {"$lte": ["$quantity", "$low_stock"]}
        }))
