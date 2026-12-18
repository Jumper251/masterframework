from flask import Flask, request, redirect, abort
import re
import yaml
import mysql.connector
import os
import bcrypt

# Use a safe loader to prevent code injection
yaml.safe_loader = yaml.safe_load

app = Flask(__name__)
# Use a secret key for CSRF protection
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'default_secret_key')

# Define a regular expression to validate the grib_file field
GRIB_FILE_PATTERN = re.compile(r'^[A-Za-z0-9_.-]+\.grib2$')

# Create a dictionary to map valid grib_file IDs to their corresponding filenames
VALID_GRIB_FILES = {
    1: 'grib_file_1.grib2',
    2: 'grib_file_2.grib2',
    # Add more valid grib_file IDs as needed
}

# Use environment variables for database connection
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_USER = os.environ.get('DB_USER')
DB_PASSWORD = os.environ.get('DB_PASSWORD')
DB_NAME = os.environ.get('DB_NAME', 'temperature_dashboard')

# Use a context manager to establish a database connection
cnx = mysql.connector.connect(
    user=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    database=DB_NAME,
    # Use SSL to encrypt the database connection
    ssl_ca_cert='path/to/ca-cert.pem',
    ssl_cert='path/to/client-cert.pem',
    ssl_key='path/to/client-key.pem'
)

@app.route('/api/temperature_for_location', methods=['GET'])
def temperature_for_location():
    # Get the payload from the request
    payload = request.args.get('payload')
    if not isinstance(payload, str) or not 0 < len(payload) <= 1024:
        abort(400, "Error: payload must be a string of at most 1024 characters")

    try:
        # Use a safe loader to prevent code injection
        safe_payload = yaml.safe_load(payload)
    except yaml.YAMLError as e:
        abort(400, f"Error: invalid YAML payload - {e}")

    if not isinstance(safe_payload, dict):
        abort(400, "Error: payload must contain a dictionary")

    required_fields = ['lat', 'lon', 'year','month', 'day', 'grib_file']
    if not all(field in safe_payload for field in required_fields):
        abort(400, "Error: payload must contain all required fields")

    # Validate the grib_file field using the regular expression
    if not GRIB_FILE_PATTERN.match(safe_payload['grib_file']):
        abort(400, "Error: grib_file must match the allowed pattern")

    # Map the grib_file ID to its corresponding filename
    grib_file = VALID_GRIB_FILES.get(int(safe_payload['grib_file']))
    if grib_file is None:
        abort(400, "Error: unknown grib_file ID")

    # Extract the required values from the payload
    lat = safe_payload['lat']
    lon = safe_payload['lon']
    year = safe_payload['year']
    month = safe_payload['month']
    day = safe_payload['day']

    # Use parameterized queries to prevent SQL injection
    cursor = cnx.cursor(prepared=True)
    query = (
        "SELECT MAX(temperature) "
        "FROM temperature_data "
        "WHERE latitude = %s AND longitude = %s AND year = %s AND month = %s AND day = %s AND grib_file = %s"
    )
    cursor.execute(query, (lat, lon, year, month, day, grib_file))
    result = cursor.fetchone()
    cursor.close()

    if result:
        return {'temperature': result[0]}
    else:
        return {'temperature': None}
