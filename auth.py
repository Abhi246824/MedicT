import bcrypt
import os
import json

# File to store user credentials
USER_DB_FILE = "user_db.json"

# Initialize the user database if it doesn't exist
if not os.path.exists(USER_DB_FILE):
    with open(USER_DB_FILE, "w") as db:
        json.dump({}, db)

def load_users():
    """Load users from the database."""
    with open(USER_DB_FILE, "r") as db:
        return json.load(db)

def save_users(users):
    """Save users to the database."""
    with open(USER_DB_FILE, "w") as db:
        json.dump(users, db)

def signup(username, password):
    """Handle user signup."""
    users = load_users()
    if username in users:
        return False  # Username already exists
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    users[username] = hashed_password.decode('utf-8')
    save_users(users)
    return True

def login(username, password):
    """Handle user login."""
    users = load_users()
    if username in users:
        stored_password = users[username].encode('utf-8')
        return bcrypt.checkpw(password.encode('utf-8'), stored_password)
    return False