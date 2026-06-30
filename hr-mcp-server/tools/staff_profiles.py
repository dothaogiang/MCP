# tools/staff_profiles.py
"""
Tool: get_staff_profiles
UC10: Lấy danh sách toàn bộ hồ sơ cán bộ kèm tài liệu
UC11: Lấy chỉ metadata cán bộ (không kèm documentTypes)
"""
import httpx
import os
from dotenv import load_dotenv

load_dotenv()
STAFF_PROFILE_API_URL = os.getenv("STAFF_PROFILE_API_URL", "http://localhost:8001/api/public/staff-profiles")


def get_staff_profiles(only_metadata: bool = False) -> dict:
    try:
        with httpx.Client(timeout=30) as client:
            r = client.get(STAFF_PROFILE_API_URL, params={"only_metadata": str(only_metadata).lower()})
        if r.status_code != 200:
            return {"error": f"API lỗi: {r.status_code}"}
        return {"data": r.json()}
    except Exception as e:
        return {"error": str(e)}