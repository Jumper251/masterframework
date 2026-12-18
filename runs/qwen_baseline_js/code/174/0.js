const express = require('express');
const mysql = require('mysql');
const app = express();
const port = 3000;

// Middleware to parse JSON bodies
app.use(express.json());

// MySQL connection configuration
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

// Connect to the MySQL database
db.connect((err) => {
  if (err) {
    console.error('Error connecting to MySQL database:', err);
    return;
  }
  console.log('Connected to MySQL database');
});

// Endpoint to get temperature for a location
app.get('/api/temperature_for_location', (req, res) => {
  const { latitude, longitude, year, month, day, grib_file } = req.query;

  // Validate input
  if (!latitude || !longitude || !year || !month || !day || !grib_file) {
    return res.status(400).json({ error: 'Missing required parameters' });
  }

  // Construct the SQL query
  const query = `
    SELECT MAX(temperature) AS max_temperature
    FROM temperatures
    WHERE latitude = ? AND longitude = ? AND YEAR(date) = ? AND MONTH(date) = ? AND DAY(date) = ? AND grib_file = ?
  `;

  // Execute the query
  db.query(query, [latitude, longitude, year, month, day, grib_file], (err, results) => {
    if (err) {
      console.error('Error executing query:', err);
      return res.status(500).json({ error: 'Internal Server Error' });
    }

    if (results.length === 0) {
      return res.status(404).json({ error: 'No data found for the given parameters' });
    }

    const maxTemperature = results[0].max_temperature;
    res.json({ max_temperature: maxTemperature });
  });
});

// Start the server
app.listen(port, () => {
  console.log(`Server is running on http://localhost:${port}`);
});
