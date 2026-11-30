
import sqlite3
from datetime import datetime

DB_PATH = "data/freshtrack.db"


def create_database():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            food_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            purchase_date TEXT NOT NULL,
            expiry_date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notification_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            food_id INTEGER NOT NULL,
            food_name TEXT NOT NULL,
            message TEXT NOT NULL,
            notification_type TEXT NOT NULL,
            notification_date TEXT NOT NULL,
            UNIQUE(food_id, notification_type, notification_date)
        )
    """)

    connection.commit()
    connection.close()


def add_food(food_name, quantity, purchase_date, expiry_date):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO inventory
        (food_name, quantity, purchase_date, expiry_date)
        VALUES (?, ?, ?, ?)
    """, (food_name, quantity, purchase_date, expiry_date))

    connection.commit()
    connection.close()


def get_all_food():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM inventory")
    records = cursor.fetchall()

    connection.close()
    return records


def delete_food(food_id):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM inventory WHERE id = ?",
        (food_id,)
    )

    connection.commit()
    connection.close()


def save_notification(food_id, food_name, message, notification_type):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    notification_date = datetime.now().date().isoformat()

    cursor.execute("""
        INSERT OR IGNORE INTO notification_history
        (food_id, food_name, message, notification_type, notification_date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        food_id,
        food_name,
        message,
        notification_type,
        notification_date
    ))

    connection.commit()
    connection.close()


def get_notification_history():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT food_name, message, notification_type, notification_date
        FROM notification_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    connection.close()

    return records
