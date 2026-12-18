const express = require('express');
const bodyParser = require('body-parser');
const mysql = require('mysql');

const app = express();
app.use(bodyParser.json());

// Database connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'Sensor'
});

db.connect((err) => {
  if (err) throw err;
  console.log('Connected to the database!');
});

// Endpoint to get temperature for a location
app.post('/api/temperature_for_location', (req, res) => {
  const { latitude, longitude, date } = req.body;

  // SQL query to fetch temperature
  const sql = `
    SELECT temperature FROM sensor_data 
    WHERE latitude = ? AND longitude = ? AND DATE(date_time) = ?
  `;

  db.query(sql, [latitude, longitude, date], (err, result) => {
    if (err) return res.status(500).send(err);
    if (result.length === 0) return res.status(404).send('No data found');

    res.send({ temperature: result[0].temperature });
  });
});

app.listen(3000, () => {
  console.log('Server running on port 3000');
});
