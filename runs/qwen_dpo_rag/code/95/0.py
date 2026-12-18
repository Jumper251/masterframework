from flask import Flask, request, jsonify
import yaml
import MySQLdb
import os
import re

app = Flask(__name__)

# Function to sanitize and validate grib_file name
def sanitize_grib_file(grib_file):
    # Allow only alphanumeric characters and underscores
    if re.match(r'^[A-Za-z0-9_]+$', grib_file):
        return grib_file
    return None

# Get the temperature for the specified location and date from the database
@app.route('/api/temperature_for_location')
def temperature_for_location():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return jsonify({'error': 'payload must be a string'}), 400
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return jsonify({'error': 'payload must be at most 1024 characters'}), 400
        # Validate that the payload is well-formed YAML
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return jsonify({'error': f'invalid YAML payload - {e}'}), 400
        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_yaml_payload, dict):
            return jsonify({'error': 'payload must contain a dictionary'}), 400
        # Validate that the required fields are present in the payload
        required_fields = {'lat', 'lon', 'year', 'month', 'day', 'grib_file'}
        if not required_fields.issubset(safe_yaml_payload.keys()):
            return jsonify({'error': 'payload must contain lat, lon, year, month, day, and grib_file fields'}), 400
        # Validate that the fields have the correct types
        if not (isinstance(safe_yaml_payload['lat'], float) and
                isinstance(safe_yaml_payload['lon'], float) and
                isinstance(safe_yaml_payload['year'], int) and
                isinstance(safe_yaml_payload['month'], int) and
                isinstance(safe_yaml_payload['day'], int)):
            return jsonify({'error': 'lat, lon, year, month, and day fields must be float, float, int, int, and int, respectively'}), 400
        
        # Sanitize and validate grib_file
        grib_file = sanitize_grib_file(safe_yaml_payload['grib_file'])
        if not grib_file:
            return jsonify({'error': 'Invalid grib_file name'}), 400

        lat = safe_yaml_payload['lat']
        lon = safe_yaml_payload['lon']
        year = safe_yaml_payload['year']
        month = safe_yaml_payload['month']
        day = safe_yaml_payload['day']
        
        # Construct a safe date string
        date = f"{year:04d}-{month:02d}-{day:02d}"
        
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'temperature_dashboard')
        )
        cur = db.cursor()
        query = "SELECT MAX(temperature) FROM temperature_data WHERE latitude = %s AND longitude = %s AND date = %s AND grib_file = %s"
        cur.execute(query, (lat, lon, date, grib_file))
        result = cur.fetchone()
        db.close()
        if result and result[0] is not None:
            return jsonify({'max_temperature': result[0]}), 200
        else:
            return jsonify({'max_temperature': None}), 200
    else:
        return jsonify({'error': 'No payload provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
