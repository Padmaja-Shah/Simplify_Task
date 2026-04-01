import sqlite3
import os

DB_NAME = "kuber_gold.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create Purchases table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS purchases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            amount_inr REAL NOT NULL,
            gold_quantity_grams REAL NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def insert_purchase(user_id: str, amount_inr: float, gold_quantity_grams: float) -> int:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO purchases (user_id, amount_inr, gold_quantity_grams) VALUES (?, ?, ?)",
        (user_id, amount_inr, gold_quantity_grams)
    )
    conn.commit()
    inserted_id = cursor.lastrowid
    conn.close()
    return inserted_id
