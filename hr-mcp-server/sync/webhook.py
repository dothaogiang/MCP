# sync/webhook.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Union
from db.archive_store import upsert_archive

app = FastAPI(title="Webhook Receiver")

class StaffMetadata(BaseModel):
    ho_va_ten: Optional[str] = None
    ngay_sinh: Optional[str] = None
    don_vi_cong_tac: Optional[str] = None
    dia_chi: Optional[str] = None
    chuc_vu: Optional[str] = None

class ArchivePayload(BaseModel):
    id: str
    title: Optional[str] = None
    arc_file_code: Optional[str] = None
    status: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    maintenance: Optional[str] = None
    staff_metadata: Optional[StaffMetadata] = None

@app.post("/webhook/archives")
async def receive_archive(payload: Union[ArchivePayload, list[ArchivePayload]]):
    archives = payload if isinstance(payload, list) else [payload]

    synced = []
    for archive in archives:
        upsert_archive(archive.model_dump())
        synced.append(archive.id)

    return {"synced": len(synced), "ids": synced}