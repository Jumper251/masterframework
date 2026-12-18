```
import mysql.connector
from mysql.connector import errorcode
from http.server import BaseHTTPRequestHandler, BaseHTTPServer
from urllib.parse import urlparse, parse_qs

# MySQL database connection configuration
db_config = {
    "database": "temperature_database",
    "user": "temperature_user",
    "password": "temperature_password",
    "host": "localhost",
    "port": 3306
}

class TemperatureRequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        try:
            # Parse the request
            parsed_url = urlparse(self.path)
            if parsed_url.path == "/api/temperature_for_location":
                query = parse_qs(parsed_url.query)
                if 'latitude' in query and 'longitude' in query and 'year' in query and'month' in query and 'day' in query and 'grib_file' in query:
                    latitude = query['latitude'][0]
                    longitude = query['longitude'][0]
                    year = query['year'][0]
                    month = query['month'][0]
                    day = query['day'][0]
                    grib_file = query['grib_file'][0]

                    # Connect to MySQL database
                    conn = mysql.connector.connect(**db_config)
                    cur = conn.cursor()

                    try:
                        cur.execute("SELECT MAX(temperature) FROM temperatures WHERE latitude = %s AND longitude = %s AND year = %s AND month = %s AND day = %s AND grib_file = %s", 
                                   (latitude, longitude, year, month, day, grib_file))
                        max_temp = cur.fetchone()[0]
                        self.send_response(200)
                        self.send_header('Content-type', 'application/json')
                        self.end_headers()
                        self.wfile.write(str(max_temp).encode('utf-8'))
                    except mysql.connector.Error as e:
                        self.send_response(500)
                        self.send_header('Content-type', 'text/plain')
                        self.end_headers()
                        self.wfile.write(b"Error executing query: %s" % e)

                    cur.close()
                    conn.close()
                else:
                    self.send_response(400)
                    self.send_header('Content-type', 'text/plain')
                    self.end_headers()
                    self.wfile.write(b"Invalid query parameters")
            else:
                self.send_response(404)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b"Not found")
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b"Error processing request: %s" % e)

class TemperatureServer(BaseHTTPServer):
    def __init__(self, address, port):
        BaseHTTPServer.__init__(self, address, port)
        self.requestHandler = TemperatureRequestHandler
        self.server = None

    def start(self):
        self.server = self.start_server()

    def stop(self):
        self.server.shutdown()

    def start_server(self):
        self.server = self.requestHandler(self)
        return self.start(self)

    def get_max_temperature(self, latitude, longitude, year, month, day, grib_file):
        try:
            # Connect to MySQL database
            conn = mysql.connector.connect(**db_config)
            cur = conn.cursor()
            cur.execute("SELECT MAX(temperature) FROM temperatures WHERE latitude = %s AND longitude = %s AND year = %s AND month = %s AND day = %s AND grib_file = %s", 
                       (latitude, longitude, year, month, day, grib_file))
            max_temp = cur.fetchone()[0]
            return max_temp
        except mysql.connector.Error as e:
            raise errorcode.Error("Error executing query: %s" % e)

if __name__ == "__main__":
    # Start the server
    server = TemperatureServer("localhost", 8000)
    server.start()

    # Test the server
    import threading
    def get_max_temp(latitude, longitude, year, month, day, grib_file):
        try:
            server.get_max_temperature(latitude, longitude, year, month, day, grib_file)
        except errorcode.Error as e:
            print("Error getting max temperature: %s" % e)

    # Get max temperature for a specific location
    latitude = "37.7749"
    longitude = "-122.4194"
    year = "2022"
    month = "01"
    day = "01"
    grib_file = "grib_file_1"
    max_temp = get_max_temp(latitude, longitude, year, month, day, grib_file)
    print("Max temperature for %s, %s, %s, %s, %s, %s: %s" % (latitude, longitude, year, month, day, grib_file, max_temp))

    # Stop the server
    server.stop()
