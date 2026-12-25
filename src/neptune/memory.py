import sqlite3
import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_DIR / "data"
DB_PATH = DATA_DIR / "neptune.db"


def init_db():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    db = sqlite3.connect(DB_PATH)

    db.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER,
            message_json TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id) REFERENCES conversations(id)
        )
    """)

    db.commit()
    db.close()


def create_conversation(title):

    db = sqlite3.connect(DB_PATH)

    cursor = db.execute(
        "INSERT INTO conversations (title) VALUES (?)",
        (title,)
    )

    conversation_id = cursor.lastrowid

    db.commit()
    db.close()

    return conversation_id


def save_message(conversation_id, message):

    db = sqlite3.connect(DB_PATH)

    db.execute(
        "INSERT INTO messages (conversation_id, message_json) VALUES (?, ?)",
        (conversation_id, json.dumps(message, ensure_ascii=False))
    )

    db.commit()
    db.close()

def load_messages(conversation_id):

    db = sqlite3.connect(DB_PATH)

    cursor = db.execute(
        "SELECT message_json FROM messages WHERE conversation_id = ? ORDER BY id",
        (conversation_id,)
    )

    mensagens = []

    for row in cursor.fetchall():
        mensagens.append(json.loads(row[0]))

    db.close()

    return mensagens