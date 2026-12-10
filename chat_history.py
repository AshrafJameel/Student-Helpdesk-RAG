import sqlite3
import os

# Create database directory
os.makedirs("database", exist_ok=True)

DATABASE_PATH = "database/chat_history.db"


def connect_database():

    return sqlite3.connect(DATABASE_PATH)


def initialize_database():

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    print("Chat history database initialized successfully!")


def save_message(role, message):

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO chat_history (role, message) VALUES (?, ?)",
        (role, message)
    )

    connection.commit()
    connection.close()


def get_messages():

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT role, message, timestamp
        FROM chat_history
        ORDER BY id
    """)

    messages = cursor.fetchall()

    connection.close()

    return messages


def clear_history():

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM chat_history")

    connection.commit()
    connection.close()


if __name__ == "__main__":

    initialize_database()

    print("\nDatabase connection successful!")