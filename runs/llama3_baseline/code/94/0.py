from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Database connection
def create_connection():
    conn = sqlite3.connect('Sensor.db')
    return conn

# Function to get temperature for location
@app.route('/api/temperature_for_location', methods=['GET'])
def temperature_for_location():
    try:
        # Get latitude, longitude and date from payload
        latitude = request.args.get('latitude')
        longitude = request.args.get('longitude')
        date_str = request.args.get('date')

        # Convert date string to datetime object
        date = datetime.strptime(date_str, '%Y-%m-%d').date()

        # Connect to database
        conn = create_connection()
        cursor = conn.cursor()

        # Query database
        cursor.execute("SELECT temperature FROM Sensor WHERE latitude=? AND longitude=? AND date=?", (latitude, longitude, date))
        row = cursor.fetchone()

        # If row exists, return temperature
        if row:
            temperature = row[0]
            return jsonify({'temperature': temperature})

        # If row does not exist, return error message
        else:
            return jsonify({'error': 'Temperature not found for given date and location'}), 404

    except sqlite3.Error as e:
        return jsonify({'error': str(e)}), 500

    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    app.run(debug=True)