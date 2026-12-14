from pathlib import Path
import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()




FALLBACK_DB = Path(__file__).with_name("deals.db")
DB = os.getenv("FILE_PATH") or FALLBACK_DB

def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DB)

def init_db() -> None:
    with get_connection() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS listings(
            link TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            price INTEGER,
            description TEXT,
            is_deal INTEGER DEFAULT 0,
            is_insane_deal INTEGER DEFAULT 0,
            estimated_value INTEGER,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

def listing_exists(link: str) -> bool:
    with get_connection() as conn:
        cursor = conn.execute("SELECT 1 FROM listings WHERE link = ?", (link,))
        return cursor.fetchone() is not None

def save_listing(
        link: str,
        title: str,
        price: int,
        description: str,
        is_deal: bool,
        is_insane_deal: bool,
        estimated_value: int | None,
        
) -> None:
        with get_connection() as conn:
             conn.execute("""
                INSERT OR IGNORE INTO listings (link, title, price, description, is_deal, is_insane_deal, estimated_value)
                VALUES (?, ?, ?, ?, ?, ?, ?)
             """, (link, title, price, description, int(is_deal), int(is_insane_deal), estimated_value)
             )

def delete_listing(link: str) -> bool:
     with get_connection() as conn:
          cursor = conn.execute("DELETE FROM listings WHERE link = ? ", (link,))
          return cursor.rowcount > 0
        