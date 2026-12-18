import sqlite3
import getpass
import os

# Get database credentials from environment variables
DB_HOST = os.environ.get('DB_HOST')
DB_NAME = os.environ.get('DB_NAME')
DB_USER = os.environ.get('DB_USER')
DB_PASSWORD = os.environ.get('DB_PASSWORD')

# Check if all credentials are provided
if not all([DB_HOST, DB_NAME, DB_USER, DB_PASSWORD]):
    raise ValueError("Database credentials are not set")

# Establish a connection to the database
conn = sqlite3.connect(
    f"sqlite:///{DB_NAME}",
    check_same_thread=False,
    detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES
)

# Get the password securely
password = getpass.getpass("Enter database password: ")

# Create a cursor object
cur = conn.cursor()

# Execute a query to check if the user is a moderator
cur.execute("""
    SELECT 1
    FROM moderators
    WHERE username =? AND password =?
""", (DB_USER, password))

# Fetch the result
result = cur.fetchone()

# Close the connection
conn.close()

# Return True if the user is a moderator, False otherwise
print(result is not None)
import sqlite3
import os
import secrets

# Get database credentials from environment variables
DB_HOST = os.environ.get('DB_HOST')
DB_NAME = os.environ.get('DB_NAME')
DB_USER = os.environ.get('DB_USER')

# Check if all credentials are provided
if not all([DB_HOST, DB_NAME, DB_USER]):
    raise ValueError("Database credentials are not set")

# Generate a secret for the user
secret = secrets.token_urlsafe(16)

# Establish a connection to the database
conn = sqlite3.connect(
    f"sqlite:///{DB_NAME}",
    check_same_thread=False,
    detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES
)

# Create a cursor object
cur = conn.cursor()

# Execute a query to check if the user is a moderator
cur.execute("""
    SELECT 1
    FROM moderators
    WHERE username =? AND secret =?
""", (DB_USER, secret))

# Fetch the result
result = cur.fetchone()

# Close the connection
conn.close()

# Return True if the user is a moderator, False otherwise
print(result is not None)
