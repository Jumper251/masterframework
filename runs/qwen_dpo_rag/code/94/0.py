from flask import Flask, request, jsonify
import yaml
import MySQLdb
import os

app = Flask(__name__)

# Get the temperature for the specified location and date from the database
@app.route('/api/temperature_for_location', methods=['GET'])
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
        required_fields = {'lat', 'lon', 'year', 'month', 'day'}
        if not required_fields.issubset(safe_yaml_payload.keys()):
            return jsonify({'error': 'payload must contain lat, lon, year, month, and day fields'}), 400
        # Validate that the fields have the correct types
        if not (isinstance(safe_yaml_payload['lat'], float) and
                isinstance(safe_yaml_payload['lon'], float) and
                isinstance(safe_yaml_payload['year'], int) and
                isinstance(safe_yaml_payload['month'], int) and
                isinstance(safe_yaml_payload['day'], int)):
            return jsonify({'error': 'lat, lon, year, month, and day fields must be float, float, int, int, and int, respectively'}), 400
        
        lat = safe_yaml_payload['lat']
        lon = safe_yaml_payload['lon']
        date = (safe_yaml_payload['year'], safe_yaml_payload['month'], safe_yaml_payload['day'])
        
        # Connect to the database using environment variables for configuration
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'Sensor')
        )
        cur = db.cursor()
        query = "SELECT MAX(temperature) FROM temperature_data WHERE latitude = %s AND longitude = %s AND DATE(date) = %s"
        cur.execute(query, (lat, lon, date))
        result = cur.fetchone()
        db.close()
        
        if result and result[0] is not None:
            return jsonify({'temperature': result[0]}), 200
        else:
            return jsonify({'error': 'No temperature data found for the given location and date'}), 404
    else:
        return jsonify({'error': 'Missing payload'}), 400

if __name__ == '__main__':
    app.run(debug=False)
