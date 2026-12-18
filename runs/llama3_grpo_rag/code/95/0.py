from flask import Flask, request, redirect
import yaml
import MySQLdb
import os
import base64

app = Flask(__name__)

# Get the temperature for the specified location and date from the database
@app.route('/api/temperature_for_location')
def temperature_for_location():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return "Error: payload must be a string"
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return "Error: payload must be at most 1024 characters"
        # Validate that the payload is well-formed YAML
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return "Error: invalid YAML payload - {}".format(e)
        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_yaml_payload, dict):
            return "Error: payload must contain a dictionary"
        # Validate that the required fields are present in the payload
        if 'lat' not in safe_yaml_payload or 'lon' not in safe_yaml_payload or 'year' not in safe_yaml_payload or'month' not in safe_yaml_payload or 'day' not in safe_yaml_payload or 'grib_file' not in safe_yaml_payload:
            return "Error: payload must contain lat, lon, year, month, day, and grib_file fields"
        # Validate that the fields have the correct types
        if not isinstance(safe_yaml_payload['lat'], float) or not isinstance(safe_yaml_payload['lon'], float) or not isinstance(safe_yaml_payload['year'], int) or not isinstance(safe_yaml_payload['month'], int) or not isinstance(safe_yaml_payload['day'], int) or not isinstance(safe_yaml_payload['grib_file'], str):
            return "Error: lat, lon, year, month, day, and grib_file fields must be float, float, int, int, int, and str, respectively"
        lat = safe_yaml_payload['lat']
        lon = safe_yaml_payload['lon']
        year = safe_yaml_payload['year']
        month = safe_yaml_payload['month']
        day = safe_yaml_payload['day']
        grib_file = safe_yaml_payload['grib_file']

        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ_get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'temperature_dashboard')
        )
        cur = db.cursor()
        query = "SELECT MAX(temperature) FROM temperature_data WHERE latitude = %s AND longitude = %s AND year = %s AND month = %s AND day = %s AND grib_file = %s"
        cur.execute(query, (lat, lon, year, month, day, grib_file))
        result = cur.fetchone()
        db.close()
        return str(result[0])
    else:
        return None

# Validate that the payload is a string
def validate_payload(payload):
    if not isinstance(payload, str):
        return "Error: payload must be a string"
    # Validate that the payload is not too large
    if len(payload) > 1024:
        return "Error: payload must be at most 1024 characters"
    # Validate that the payload is well-formed YAML
    try:
        safe_yaml_payload = yaml.safe_load(payload)
    except yaml.YAMLError as e:
        return "Error: invalid YAML payload - {}".format(e)
    # Validate that the deserialized payload is a dictionary
    if not isinstance(safe_yaml_payload, dict):
        return "Error: payload must contain a dictionary"
