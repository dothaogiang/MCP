# sync/fetch_archives.py
import httpx
import os
from dotenv import load_dotenv
from db.archive_store import upsert_archive

load_dotenv()

SEARCH_API_URL = os.getenv("SEARCH_API_URL")

def sync_all_archives():
    """Kéo toàn bộ archive từ Search API, upsert vào PostgreSQL"""
    print("Bắt đầu sync archives...")

    with httpx.Client() as client:
        response = client.get(SEARCH_API_URL)
        data = response.json()

    archives = data.get("data", [])
    for archive in archives:
        upsert_archive(archive)
        print(f"  ✓ Synced: {archive['id']} — {archive['title']}")

    print(f"Xong! Tổng: {len(archives)} archives.")

if __name__ == "__main__":
    sync_all_archives()