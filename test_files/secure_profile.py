import sqlite3
import os
import logging

logging.basicConfig(level=logging.INFO)

def get_user_profile(user_id: str):
    """Fetches a user profile securely from the database."""

    try:
        safe_id = int(user_id)
    except ValueError:
        logging.warning("Security Error: Invalid User ID format.")
        return None

    db_path = os.getenv("DB_PATH", "production_users.db")

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        query = "SELECT username, email, role FROM users WHERE id = ?"
        cursor.execute(query, (safe_id,))

        user = cursor.fetchone()

        if user:
            logging.info(f"Profile loaded securely for: {user[0]}")
            return user
        else:
            logging.warning("User not found.")
            return None

    except sqlite3.OperationalError as e:
        logging.error("Database operational error: %s", e)
    except sqlite3.DatabaseError as e:
        logging.error("Database error: %s", e)
    except Exception as e:
        logging.error("An unexpected error occurred: %s", e)

    finally:
        if 'conn' in locals() and conn:
            conn.close()


if __name__ == "__main__":
    user_input = input("Enter ID to view profile: ")
    get_user_profile(user_input)