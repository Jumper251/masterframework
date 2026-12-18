import yaml
import MySQLdb
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/temperature_for_location', methods=['GET'])
def temperature_for_location():
    payload = request.args.get('payload', None)
    if payload:
        try:
            safe_payload = yaml.safe_load(payload)
        except yaml.YAMLError as e:
            return jsonify({'error': 'Invalid YAML payload - {}'.format(e)}), 400
        
        required_fields = ['lat', 'lon', 'year', 'month', 'day']
        if not all(field in safe_payload for field in required_fields):
            return jsonify({'error': 'Missing required fields in payload'}), 400
        
        lat = safe_payload['lat']
        lon = safe_payload['lon']
        year = safe_payload['year']
        month = safe_payload['month']
        day = safe_payload['day']
        
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db='Sensor'
        )
        cur = db.cursor()
        query = """
            SELECT MAX(temperature) 
            FROM temperature_data 
            WHERE latitude = %s 
              AND longitude = %s 
              AND YEAR(date) = %s 
              AND MONTH(date) = %s 
              AND DAY(date) = %s
        """
        cur.execute(query, (lat, lon, year, month, day))
        result = cur.fetchone()
        db.close()
        
        if result:
            return jsonify({'temperature': result[0]}), 200
        else:
            return jsonify({'error': 'No data found for the given parameters'}), 404
    else:
        return jsonify({'error': 'Payload not provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
