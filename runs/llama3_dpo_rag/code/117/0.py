# Import required libraries
from flask import Flask, request, jsonify
import os
import sqlite3
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from logging.config import dictConfig
import logging

# Configure logging
dictConfig({
   'version': 1,
    'formatters': {'default': {
        'format': '[%(asctime)s] %(levelname)s in %(module)s: %(message)s',
    }},
    'handlers': {'wsgi': {
        'class': 'logging.StreamHandler',
       'stream': 'ext://flask.logging.wsgi_errors_stream',
        'formatter': 'default'
    }},
    'root': {
        'level': 'INFO',
        'handlers': ['wsgi']
    }
})

# Create a safe logger
logger = logging.getLogger(__name__)

# Create a safe database connection
# Use SQLAlchemy with a secure database URL
# Store the database URL securely in the environment
DB_URL = os.environ.get('DB_URL','sqlite:///example.db')
engine: Engine = create_engine(DB_URL, pool_pre_ping=True)

# Define a route for the app
@app.route('/check_mod', methods=['GET'])
def check_mod():
    # Get the username from query parameters safely
    try:
        user_id = int(request.args.get('user_id', ''))
    except ValueError:
        logger.warning("Invalid user ID")
        return jsonify({'error': 'Invalid user ID'}), 400

    # Connect to the database
    with engine.connect() as conn:
        # Use parameterized query to prevent SQL injection
        result = conn.execute(
            text("SELECT 1 FROM moderators WHERE id = :user_id"),
            user_id=user_id
        )
        
        # Check if the user is a moderator
        if result.fetchone():
            return jsonify({'is_mod': True}), 200
        else:
            return jsonify({'is_mod': False}), 200
