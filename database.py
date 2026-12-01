
import os
import sqlite3

def get_connection():
    os.makedirs("database", exist_ok=True)

    connection = sqlite3.connect("database/trippilot.db")
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            destination TEXT NOT NULL,
            start_date TEXT,
            end_date TEXT,
            budget REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER,
            item_id TEXT,
            item_type TEXT,
            status TEXT DEFAULT 'confirmed',
            FOREIGN KEY (trip_id) REFERENCES trips(id)
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_tables()
    print("Database and tables created successfully!")
