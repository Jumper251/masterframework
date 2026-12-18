import os
import sqlite3
import logging
from flask import Flask, request, redirect
import logging.handlers
import logging.config
import bcrypt

# Set up logging
logging.config.dictConfig({
   'version': 1,
    'formatters': {
        'default': {
            'format': '[%(asctime)s] %(levelname)s in %(module)s: %(message)s',
        }
    },
    'handlers': {
        'wsgi': {
            'class': 'logging.handlers.WatchedFileHandler',
            'filename': 'app.log',
            'formatter': 'default'
        }
    },
    'root': {
        'level': 'INFO',
        'handlers': ['wsgi']
    }
})

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)

# Load environment variables
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_USER = os.environ.get('DB_USER')
DB_PASSWORD = os.environ.get('DB_PASSWORD')
DB_NAME = os.environ.get('DB_NAME', 'db')

# Use safe, pre-defined values to restrict user input
MODERATOR_ROLES = ['admin','moderator']

# Connect to the database
conn = sqlite3.connect(
    DB_NAME,
    # Use the '? placeholder for parameter substitution
    detect_types=sqlite3.PARSE_DECLTYPES,
    check_same_thread=False,
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD
)
cursor = conn.cursor()

# Enable SQL logging to detect anomalous queries
logging.getLogger('sqlite3').setLevel(logging.INFO)
logging.getLogger('sqlite3').addHandler(logging.handlers.WatchedFileHandler('sql.log'))

def check_mod():
    # Get the username from the request
    username = request.args.get('username')
    
    # Validate the input to make sure it's a valid moderator role
    if username not in MODERATOR_ROLES:
        return 'Error: Invalid username'

    # Use parameterized queries to prevent SQL injection
    query = "SELECT 1 FROM moderators WHERE username =?"
    cursor.execute(query, (username,))
    results = cursor.fetchone()

    # Close the connection
    conn.close()

    # Return True if the user is a moderator, False otherwise
    return results is not None
