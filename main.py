print("Hello, World!")
print(2)

"""
Pull Request Title: Add authentication helpers and background processing

Summary:
This pull request introduces authentication utilities, database access logic,
and a background worker for periodic processing. The goal is to improve
user management and automate recurring tasks.

Please review security, runtime stability, and documentation impact
before merging.
"""

import os
import time
import sqlite3
import pickle


# ======================================================
# Configuration & Secrets (Security Agent)
# ======================================================

# ❌ Hardcoded secret (security issue)
API_SECRET_KEY = "sk_live_1234567890abcdef123456"

# ❌ Hardcoded database password
DB_PASSWORD = "admin123"


# ======================================================
# Authentication Logic (Security + Ghostwriter)
# ======================================================

def authenticate_user(username, password):
    """
    Authenticate a user against the database.
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # ❌ SQL injection vulnerability
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)

    return cursor.fetchone()


# ======================================================
# Data Processing Utilities (Security + Runtime)
# ======================================================

def load_user_profile(data):
    """
    Load a serialized user profile.
    """
    # ❌ Unsafe deserialization
    return pickle.loads(data)


def calculate_score(a, b):
    """
    Calculate a user score.
    """
    return a / b   # ❌ Possible ZeroDivisionError


def log_processing_result():
    """
    Log the result of processing.
    """
    print(result)  # ❌ Undefined variable (runtime issue)


# ======================================================
# Background Worker (Runtime + Ghostwriter)
# ======================================================

def run_background_worker():
    """
    Background worker for periodic tasks.
    """
    while True:        # ❌ Infinite loop
        time.sleep(2)


# ======================================================
# Error Handling Anti-Pattern (Security)
# ======================================================

def silent_failure():
    try:
        risky_operation()
    except:
        pass           # ❌ Bare except hides errors


def risky_operation():
    do_something()     # ❌ Undefined function (runtime issue)

