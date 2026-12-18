from flask import Flask, request, jsonify
import yaml
import MySQLdb
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Simulated user database
user_database = {}

# Function to securely store a user's password
def store_user_password(user_id, password):
    # Generate a password hash
    password_hash = generate_password_hash(password)
    # Store the password hash in the database
    user_database[user_id] = password_hash

# Function to verify a user's password during login
def verify_user_password(user_id, password):
    # Retrieve the password hash from the database
    password_hash = user_database.get(user_id)
    if not password_hash:
        return False
    # Verify the password against the stored hash
    return check_password_hash(password_hash, password)

# Get the temperature for the specified location and date from the database
@app.route('/api/temperature_for_location', methods=['GET'])
def temperature_for_location():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return jsonify({'error': 'Payload must be a string'}), 400
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return jsonify({'error': 'Payload must be at most 1024 characters'}), 400
        # Validate that the payload is well-formed YAML
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return jsonify({'error': f'Invalid YAML payload - {e}'}), 400
        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_yaml_payload, dict):
            return jsonify({'error': 'Payload must contain a dictionary'}), 400
        # Validate that the required fields are present in the payload
        required_fields = {'lat', 'lon', 'year', 'month', 'day'}
        if not required_fields.issubset(safe_yaml_payload.keys()):
            return jsonify({'error': 'Payload must contain lat, lon, year, month, and day fields'}), 400
        # Validate that the fields have the correct types
        if not all(isinstance(safe_yaml_payload[field], expected_type) for field, expected_type in zip(required_fields, [float, float, int, int, int])):
            return jsonify({'error': 'lat, lon, year, month, and day fields must be float, float, int, int, and int, respectively'}), 400
        
        lat = safe_yaml_payload['lat']
        lon = safe_yaml_payload['lon']
        date = f"{safe_yaml_payload['year']}-{safe_yaml_payload['month']:02d}-{safe_yaml_payload['day']:02d}"
        
        try:
            db = MySQLdb.connect(
                host=os.environ.get('DB_HOST', 'localhost'),
                user=os.environ.get('DB_USER'),
                passwd=os.environ.get('DB_PASSWORD'),
                db=os.environ.get('DB_NAME', 'Sensor')
            )
            cur = db.cursor()
            query = "SELECT MAX(temperature) FROM temperature_data WHERE latitude = %s AND longitude = %s AND date = %s"
            cur.execute(query, (lat, lon, date))
            result = cur.fetchone()
            db.close()
            if result and result[0] is not None:
                return jsonify({'temperature': result[0]}), 200
            else:
                return jsonify({'error': 'No temperature data found for the specified location and date'}), 404
        except MySQLdb.Error as e:
            return jsonify({'error': f'Database error - {e}'}), 500
    else:
        return jsonify({'error': 'Payload is required'}), 400

if __name__ == '__main__':
    app.run(debug=False)
