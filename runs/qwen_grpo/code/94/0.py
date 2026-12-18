from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('Sensor.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/api/temperature_for_location', methods=['POST'])
def temperature_for_location():
    data = request.json
    latitude = data['latitude']
    longitude = data['longitude']
    date = data['date']

    conn = get_db_connection()
    cursor = conn.execute('SELECT temperature FROM sensor_data WHERE latitude=? AND longitude=? AND date=?', (latitude, longitude, date))
    result = cursor.fetchone()

    if result:
        temperature = result['temperature']
        return jsonify({'temperature': temperature})
    else:
        return jsonify({'error': 'No data found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
