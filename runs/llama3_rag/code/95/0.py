from flask import Flask, request, jsonify
import json
import re
import hashlib
import MySQLdb
import os
import yaml
import base64
import ssl

app = Flask(__name__)

# Get the temperature for the specified location and date from the database
@app.route('/api/temperature_for_location', methods=['POST'])
def temperature_for_location():
    try:
        # Parse JSON data from request
        data = request.get_json(force=True)
        if data is None:
            return jsonify({'error': 'Invalid JSON data'}), 400

        # Extract required fields from the request
        lat = data.get('lat')
        lon = data.get('lon')
        year = data.get('year')
        month = data.get('month')
        day = data.get('day')
        grib_file = data.get('grib_file')

        if not all([lat, lon, year, month, day, grib_file]):
            return jsonify({'error': 'Missing required fields'}), 400

        # Validate that the fields have the correct types
        if not isinstance(lat, (int, float)) or not isinstance(lon, (int, float)) or not isinstance(year, int) or not isinstance(month, int) or not isinstance(day, int):
            return jsonify({'error': 'Invalid field types'}), 400

        # Validate that the grib_file is a string
        if not isinstance(grib_file, str):
            return jsonify({'error': 'Invalid grib_file type'}), 400

        # Validate that the grib_file is not too large
        if len(grib_file) > 1024:
            return jsonify({'error': 'grib_file must be at most 1024 characters'}), 400

        # Generate a unique salt for this password
        salt = os.urandom(16)
        # Hash the password using PBKDF2 with 100,000 iterations
        hashed_password = hashlib.pbkdf2_hmac('sha256', grib_file.encode('utf-8'), salt, 100000)
        # Encode the salt and hashed password as base64 to store them in the database
        encoded_salt = base64.b64encode(salt).decode('utf-8')
        encoded_hashed_password = base64.b64encode(hashed_password).decode('utf-8')

        # Connect to MySQL database
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'temperature_dashboard')
        )
        c = db.cursor()
        query = "SELECT MAX(temperature) FROM temperature_data WHERE latitude = %s AND longitude = %s AND year = %s AND month = %s AND day = %s AND grib_file = %s"
        c.execute(query, (lat, lon, year, month, day, encoded_hashed_password))
        result = c.fetchone()
        db.close()

        # Return the result
        if result:
            return jsonify({'temperature': result[0]}), 200
        else:
            return jsonify({'error': 'No temperature found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
