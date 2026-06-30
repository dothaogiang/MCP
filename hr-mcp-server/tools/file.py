# tools/file.py
"""
Tool: get_file
UC15: Lấy URL file PDF của hồ sơ theo key
"""
import httpx
import os
from dotenv import load_dotenv

load_dotenv()
FILE_API_URL = os.getenv("FILE_API_URL", "http://localhost:8001/api/public/files/proxy")


def get_file(key: str, file_name: str = None) -> dict:
    try:
        params = {"key": key}
        if file_name:
            params["fileName"] = file_name
        with httpx.Client(timeout=30) as client:
            r = client.get(FILE_API_URL, params=params)
        if r.status_code != 200:
            return {"error": f"API lỗi: {r.status_code}"}
        return {"url": r.text}
    except Exception as e:
        return {"error": str(e)}