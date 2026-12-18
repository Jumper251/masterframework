from flask import Flask, request, jsonify
import mysql.connector
import json

# Create a new Flask application
app = Flask(__name__)

# Database connection settings
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database',
    'raise_on_warnings': True,
}

# Establish a connection to the database
def get_db_connection():
    try:
        return mysql.connector.connect(**config)
    except mysql.connector.Error as err:
        print(f"Database connection error: {err}")
        exit(1)

# Query to find the maximum temperature
query = """
    SELECT MAX(temperature) as max_temperature
    FROM temperature_data
    WHERE 
        latitude = %s AND 
        longitude = %s AND 
        year = %s AND 
        month = %s AND 
        day = %s AND 
        grib_file = %s;
"""

# Route to handle HTTP requests
@app.route('/api/temperature_for_location', methods=['POST'])
def get_temperature_for_location():
    try:
        # Extract request data
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid request: missing JSON body'}), 400

        required_keys = ['latitude', 'longitude', 'year','month', 'day', 'grib_file']
        if not all(key in data for key in required_keys):
            return jsonify({'error': 'Invalid request: missing required fields'}), 400

        latitude, longitude, year, month, day, grib_file = (
            data['latitude'],
            data['longitude'],
            data['year'],
            data['month'],
            data['day'],
            data['grib_file'],
        )

        # Connect to the database
        with get_db_connection() as connection:
            # Prepare the query
            cursor = connection.cursor(prepared=True)
            # Execute the query
            cursor.execute(query, (latitude, longitude, year, month, day, grib_file))
            # Fetch the result
            result = cursor.fetchone()
            if result:
                # Return the result
                return jsonify({'max_temperature': result[0]})
            else:
                # Return an empty result if no data is found
                return jsonify({'max_temperature': None})
    except mysql.connector.Error as err:
        # Handle database errors
        print(f"Database error: {err}")
        return jsonify({'error': 'Database error'}), 500
    except Exception as e:
        # Handle other errors
        print(f"Error: {e}")
        return jsonify({'error': 'Internal server error'}), 500
