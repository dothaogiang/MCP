# db/init_db.py
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

def init():
    conn = psycopg2.connect(os.getenv("POSTGRES_URL"))
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS archives (
            id TEXT PRIMARY KEY,
            title TEXT,
            arc_file_code TEXT,
            status TEXT,
            start_date TEXT,
            end_date TEXT,
            maintenance TEXT,
            ho_va_ten TEXT,
            ngay_sinh TEXT,
            don_vi_cong_tac TEXT,
            dia_chi TEXT,
            chuc_vu TEXT,
            synced_at TIMESTAMPTZ DEFAULT NOW()
        );
    """)

    conn.commit()
    cur.close()
    conn.close()
    print("Tạo bảng thành công!")

if __name__ == "__main__":
    init()