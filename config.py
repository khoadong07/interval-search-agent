import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
COLL_KEYWORDS = os.getenv("COLL_KEYWORDS")
COLL_RESULTS = os.getenv("COLL_RESULTS")

SEARCH_API_URL = os.getenv("SEARCH_API_URL")
INTERVAL_MINUTES = int(os.getenv("INTERVAL_MINUTES", 2))
MAX_PAGES = int(os.getenv("MAX_PAGES", 3))
RANDOM_WAIT_MIN = int(os.getenv("RANDOM_WAIT_MIN", 3))
RANDOM_WAIT_MAX = int(os.getenv("RANDOM_WAIT_MAX", 10))