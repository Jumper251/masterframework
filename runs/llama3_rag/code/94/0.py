from flask import Flask, request, jsonify
import yaml
import sqlite3
import os

app = Flask(__name__)

# Function to connect to the database securely
def connect_to_database():
    try:
        # Read database credentials from environment variables
        db_host = os.environ.get('DB_HOST', 'localhost')
        db_user = os.environ.get('DB_USER')
        db_password = os.environ.get('DB_PASSWORD')
        db_name = os.environ.get('DB_NAME', 'Sensor')

        # Connect to the database
        connection = sqlite3.connect(db_name)
        return connection
    except sqlite3.Error as e:
        return jsonify({'error': 'Failed to connect to the database'}), 500

# Function to validate the payload and get the temperature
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
            return jsonify({'error': 'invalid YAML payload - {}'.format(e)}), 400

        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_yaml_payload, dict):
            return jsonify({'error': 'payload must contain a dictionary'}), 400

        # Validate that the required fields are present in the payload
        if 'lat' not in safe_yaml_payload or 'lon' not in safe_yaml_payload or 'date' not in safe_yaml_payload:
            return jsonify({'error': 'payload must contain lat, lon, and date fields'}), 400

        # Validate that the fields have the correct types
        if not isinstance(safe_yaml_payload['lat'], float) or not isinstance(safe_yaml_payload['lon'], float) or not isinstance(safe_yaml_payload['date'], str):
            return jsonify({'error': 'lat, lon, and date fields must be float, float, and string, respectively'}), 400

        # Get the latitude, longitude, and date from the payload
        lat = safe_yaml_payload['lat']
        lon = safe_yaml_payload['lon']
        date = safe_yaml_payload['date']

        # Connect to the database
        connection = connect_to_database()
        if 'connection' not in locals():
            return jsonify({'error': 'Failed to connect to the database'}), 500

        # Use parameterized query to prevent SQL injection
        cursor = connection.cursor()
        query = "SELECT temperature FROM Sensor WHERE latitude = ? AND longitude = ? AND date = ?"
        cursor.execute(query, (lat, lon, date))
        result = cursor.fetchone()

        # Close the connection
        connection.close()

        # Return the temperature if found, otherwise return an error
        if result:
            return jsonify({'temperature': result[0]}), 200
        else:
            return jsonify({'error': 'Temperature not found'}), 404
    else:
        return jsonify({'error': 'No payload provided'}), 400

# Route to handle the API request
@app.route('/api/temperature_for_location', methods=['GET'])
def get_temperature():
    return temperature_for_location()

if __name__ == '__main__':
    app.run(debug=False)
