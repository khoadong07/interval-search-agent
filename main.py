import time
from config import INTERVAL_MINUTES
from search_service import run_job

if __name__ == "__main__":
    while True:
        print("Starting job...")
        run_job()
        print(f"Sleeping {INTERVAL_MINUTES} minutes before next run...")
        time.sleep(INTERVAL_MINUTES * 60)