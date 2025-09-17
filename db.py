from pymongo import MongoClient
from datetime import datetime
from config import MONGO_URI, DB_NAME, COLL_KEYWORDS, COLL_RESULTS


def get_mongo_client():
    return MongoClient(MONGO_URI)


def get_keywords():
    client = get_mongo_client()
    try:
        db = client[DB_NAME]
        keywords = list(db[COLL_KEYWORDS].find({}, {"_id": 0, "keyword": 1}))
        print(f"Fetched {len(keywords)} keywords from database.")
        return [kw for kw in keywords if kw.get("keyword")]
    finally:
        client.close()


def save_result(keyword: str, data: list):
    client = get_mongo_client()
    try:
        db = client[DB_NAME]
        doc = {
            "keyword": keyword,
            "results": data,
            "created_at": datetime.utcnow()
        }
        db[COLL_RESULTS].insert_one(doc)
        print(f"Saved results for keyword '{keyword}'")
    finally:
        client.close()
