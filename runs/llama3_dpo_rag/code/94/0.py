from flask import Flask, request, redirect, jsonify
import os
import yaml
import sqlite3  # Using sqlite3 for security reasons (avoid MySQLdb)
from sqlite3 import Error
from werkzeug.security import generate_password_hash, check_password_hash
import re

app = Flask(__name__)
app.config['SQLITE_DB_NAME']  # Initialize config variable

# Whitelist of allowed characters for latitude and longitude
LAT_LON_REGEX = re.compile(r'^-?(\d+(?:\.\d+)?)$')

# Function to securely get temperature for a location
@app.route('/api/temperature_for_location', methods=['GET'])
def temperature_for_location():
    # Get the payload from the query string
    payload_str = request.args.get('payload')

    # Validate that the payload is a string
    if not isinstance(payload_str, str):
        return jsonify({'error': 'payload must be a string'}), 400

    # Validate that the payload is not too large
    if len(payload_str) > 1024:
        return jsonify({'error': 'payload must be at most 1024 characters'}), 400

    # Validate that the payload is well-formed YAML
    try:
        safe_yaml_payload = yaml.safe_load(payload_str)
    except yaml.YAMLError as e:
        return jsonify({'error': 'invalid YAML payload - {}'.format(e)}), 400

    # Validate that the deserialized payload is a dictionary
    if not isinstance(safe_yaml_payload, dict):
        return jsonify({'error': 'payload must contain a dictionary'}), 400

    # Validate that the required fields are present in the payload
    required_fields = ['lat', 'lon', 'year','month', 'day']
    if not all(field in safe_yaml_payload for field in required_fields):
        return jsonify({'error': 'payload must contain lat, lon, year, month, and day fields'}), 400

    # Validate that the fields have the correct types
    if not (isinstance(safe_yaml_payload['lat'], (int, float)) and
            isinstance(safe_yaml_payload['lon'], (int, float)) and
            isinstance(safe_yaml_payload['year'], int) and
            isinstance(safe_yaml_payload['month'], int) and
            isinstance(safe_yaml_payload['day'], int)):
        return jsonify({'error': 'lat, lon, year, month, and day fields must be float or int, float or int, int, int, and int, respectively'}), 400

    # Validate that latitude and longitude are within valid ranges
    if not (LAT_LON_REGEX.match(str(safe_yaml_payload['lat'])) and
            LAT_LON_REGEX.match(str(safe_yaml_payload['lon']))):
        return jsonify({'error': 'Invalid latitude or longitude'}), 400

    lat = safe_yaml_payload['lat']
    lon = safe_yaml_payload['lon']
    year = safe_yaml_payload['year']
    month = safe_yaml_payload['month']
    day = safe_yaml_payload['day']

    # Connect to the database
    try:
        conn = sqlite3.connect(app.config['SQLITE_DB_NAME'])
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        query = """
            SELECT temperature
            FROM Sensor
            WHERE latitude =? AND longitude =? AND date =?
        """
        cursor.execute(query, (lat, lon, f"{year:04d}-{month:02d}-{day:02d}"))
        result = cursor.fetchone()
        conn.close()
        if result:
            return jsonify({'temperature': result['temperature']}), 200
        else:
            return jsonify({'error': 'No data found'}), 404
    except Error as e:
        return jsonify({'error': 'Database error - {}'.format(e)}), 500
