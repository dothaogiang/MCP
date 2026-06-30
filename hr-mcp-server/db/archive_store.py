# db/archive_store.py
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_conn():
    return psycopg2.connect(os.getenv("POSTGRES_URL"))

def upsert_archive(archive: dict):
    """Thêm mới hoặc cập nhật 1 archive vào PostgreSQL"""
    meta = archive.get("staff_metadata", {})
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO archives (
            id, title, arc_file_code, status,
            start_date, end_date, maintenance,
            ho_va_ten, ngay_sinh, don_vi_cong_tac, dia_chi, chuc_vu,
            synced_at
        ) VALUES (
            %(id)s, %(title)s, %(arc_file_code)s, %(status)s,
            %(start_date)s, %(end_date)s, %(maintenance)s,
            %(ho_va_ten)s, %(ngay_sinh)s, %(don_vi_cong_tac)s, %(dia_chi)s, %(chuc_vu)s,
            NOW()
        )
        ON CONFLICT (id) DO UPDATE SET
            title = EXCLUDED.title,
            status = EXCLUDED.status,
            ho_va_ten = EXCLUDED.ho_va_ten,
            ngay_sinh = EXCLUDED.ngay_sinh,
            don_vi_cong_tac = EXCLUDED.don_vi_cong_tac,
            dia_chi = EXCLUDED.dia_chi,
            chuc_vu = EXCLUDED.chuc_vu,
            synced_at = NOW()
    """, {
        "id": archive["id"],
        "title": archive["title"],
        "arc_file_code": archive.get("arc_file_code"),
        "status": archive.get("status"),
        "start_date": archive.get("start_date"),
        "end_date": archive.get("end_date"),
        "maintenance": archive.get("maintenance"),
        "ho_va_ten": meta.get("ho_va_ten"),
        "ngay_sinh": meta.get("ngay_sinh"),
        "don_vi_cong_tac": meta.get("don_vi_cong_tac"),
        "dia_chi": meta.get("dia_chi"),
        "chuc_vu": meta.get("chuc_vu"),
    })

    conn.commit()
    cur.close()
    conn.close()