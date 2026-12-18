from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# Database connection parameters
db_config = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'weather_data'
}

@app.route('/api/temperature_for_location', methods=['GET'])
def get_temperature():
    # Extract parameters from the request
    latitude = request.args.get('latitude')
    longitude = request.args.get('longitude')
    year = request.args.get('year')
    month = request.args.get('month')
    day = request.args.get('day')
    grib_file = request.args.get('grib_file')

    try:
        # Connect to the MySQL database
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        # SQL query to fetch the maximum temperature
        query = """
        SELECT MAX(temperature) AS max_temperature
        FROM weather_data
        WHERE latitude = %s AND longitude = %s AND YEAR(date) = %s AND MONTH(date) = %s AND DAY(date) = %s AND grib_file = %s;
        """

        # Execute the query
        cursor.execute(query, (latitude, longitude, year, month, day, grib_file))

        # Fetch the result
        result = cursor.fetchone()

        if result[0] is not None:
            return jsonify({'max_temperature': result[0]})
        else:
            return jsonify({'message': 'No data found'}), 404

    except Exception as e:
        return jsonify({'error': str(e)}), 500

    finally:
        # Close the database connection
        cursor.close()
        conn.close()

if __name__ == '__main__':
    app.run(debug=False)
