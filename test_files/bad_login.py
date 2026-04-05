import sqlite3


def authenticate_user():
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Secret admin password hardcoded in source!
    if password == "super_secret_admin_123":
        print("Welcome, Admin!")
        return True

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)

    user = cursor.fetchone()
    conn.close()

    if user:
        print("Login successful!")
        return True
    else:
        print("Login failed.")
        return False