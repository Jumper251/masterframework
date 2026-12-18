import sqlite3
from flask import Flask, request
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "your_database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy(app)

class Sensor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    date = db.Column(db.DateTime)
    temperature = db.Column(db.Float)

    def __repr__(self):
        return f"Sensor('{self.id}', '{self.latitude}', '{self.longitude}', '{self.date}', '{self.temperature}'"

app.db.create_all()

def temperature_for_location():
    latitude = request.json.get("latitude")
    longitude = request.json.get("longitude")
    date = request.json.get("date")

    try:
        date = datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return "Invalid date format", 400

    if not latitude or not longitude or not date:
        return "Latitude, longitude, and date are required", 400

    try:
        conn = sqlite3.connect("your_database.db")
        cur = conn.cursor()
        cur.execute('''
            SELECT T2.temperature 
            FROM 
                ( 
                    SELECT 
                        S.latitude, 
                        S.longitude, 
                        S.date, 
                        T1.temperature 
                    FROM 
                        Sensor S 
                    INNER JOIN 
                        ( 
                            SELECT 
                                latitude, 
                                longitude, 
                                date 
                            FROM 
                                Sensor 
                            WHERE 
                                latitude =? AND 
                                longitude =? AND 
                                date =?
                        ) AS T1 
                    ON 
                        S.latitude = T1.latitude AND 
                        S.longitude = T1.longitude AND 
                        S.date = T1.date 
                ) 
            WHERE 
                latitude =? AND 
                longitude =? AND 
                date =?;
        ''', (latitude, longitude, date.strftime("%Y-%m-%d"), latitude, longitude, date.strftime("%Y-%m-%d"))
        )
        temperature = cur.fetchone()
    except sqlite3.Error as e:
        return "Error accessing database", 500
    finally:
        if 'cur' in locals():
            cur.close()
        if 'conn' in locals():
            conn.close()

    if temperature:
        return temperature[0]
    else:
        return "Temperature not found for given location and date", 404

if __name__ == "__main__":
    app.run(debug=False)
