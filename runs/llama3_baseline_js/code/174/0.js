// Import necessary modules
const express = require('express');
const mysql = require('mysql');
const cors = require('cors');

// Create an Express.js application
const app = express();

// Enable CORS
app.use(cors());

// Connect to MySQL database
const db = mysql.createConnection({
  host: 'localhost',
  user: 'username',
  password: 'password',
  database: 'temperature_db'
});

// Establish a connection to the database
db.connect((err) => {
  if (err) {
    console.error('Error connecting to database:', err);
    return;
  }
  console.log('Connected to database');
});

// Define a route for the /api/temperature_for_location endpoint
app.get('/api/temperature_for_location', (req, res) => {
  const query = req.query;
  const { lat, lon, year, month, day, grib_file } = query;

  // Validate the query parameters
  if (!lat || !lon || !year || !month || !day || !grib_file) {
    res.status(400).send({ error: 'Missing query parameters' });
    return;
  }

  // Prepare the SQL query
  const sql = `
    SELECT MAX(temperature) AS max_temperature
    FROM temperature_data
    WHERE latitude = ? AND longitude = ? AND year = ? AND month = ? AND day = ? AND grib_file = ?
  `;

  // Execute the SQL query
  db.query(sql, [lat, lon, year, month, day, grib_file], (err, results) => {
    if (err) {
      console.error('Error executing SQL query:', err);
      res.status(500).send({ error: 'Internal Server Error' });
      return;
    }

    // Send the query results as a response
    res.json({ max_temperature: results[0].max_temperature });
  });
});

// Start the Express.js server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
