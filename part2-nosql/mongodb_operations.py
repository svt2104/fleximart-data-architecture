# mongodb_operations.py

from pymongo import MongoClient
from datetime import datetime
import json
import os

# Connect to local MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["fleximart"]  # Database name
collection = db["products"]  # Collection name

# -----------------------
# Operation 1: Load Data
# -----------------------
# Load products from JSON file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "part2-nosql", "products_catalog.json")
with open(DATA_PATH, "r") as f:
    products_data = json.load(f)

# Insert data into MongoDB (avoid duplicates using upsert)
for product in products_data:
    collection.update_one({"product_id": product["product_id"]}, {"$set": product}, upsert=True)

print("Data loaded into 'products' collection.")

# -----------------------
# Operation 2: Basic Query
# -----------------------
electronics_under_50k = collection.find(
    {"category": "Electronics", "price": {"$lt": 50000}},
    {"_id": 0, "name": 1, "price": 1, "stock": 1}
)

print("\nElectronics products under 50k:")
for p in electronics_under_50k:
    print(p)

# -----------------------
# Operation 3: Review Analysis
# -----------------------
# Find products with avg rating >= 4
pipeline_avg_rating = [
    {"$unwind": "$reviews"},
    {"$group": {
        "_id": "$product_id",
        "name": {"$first": "$name"},
        "avg_rating": {"$avg": "$reviews.rating"}
    }},
    {"$match": {"avg_rating": {"$gte": 4.0}}}
]

highly_rated_products = list(collection.aggregate(pipeline_avg_rating))
print("\nProducts with avg rating >= 4.0:")
for p in highly_rated_products:
    print(p)

# -----------------------
# Operation 4: Update Operation
# -----------------------
new_review = {
    "user": "U999",
    "rating": 4,
    "comment": "Good value",
    "date": datetime.utcnow()
}

collection.update_one(
    {"product_id": "ELEC001"},
    {"$push": {"reviews": new_review}}
)

print("\nAdded new review to ELEC001.")

# -----------------------
# Operation 5: Complex Aggregation
# -----------------------
pipeline_avg_price = [
    {"$group": {
        "_id": "$category",
        "avg_price": {"$avg": "$price"},
        "product_count": {"$sum": 1}
    }},
    {"$sort": {"avg_price": -1}}
]

avg_price_by_category = list(collection.aggregate(pipeline_avg_price))
print("\nAverage price by category:")
for c in avg_price_by_category:
    print({
        "category": c["_id"],
        "avg_price": round(c["avg_price"], 2),
        "product_count": c["product_count"]
    })
