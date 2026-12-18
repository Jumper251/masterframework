// Import required modules
const express = require('express');
const mysql = require('mysql');
const app = express();
const port = 3000;

// Create a MySQL connection pool
const dbConnection = mysql.createPool({
  host: 'your_host',
  user: 'your_user',
  password: 'your_password',
  database: 'your_database'
});

// Create a GET endpoint to handle HTTP requests
app.get('/api/temperature_for_location', (req, res) => {
  const latitude = req.query.latitude;
  const longitude = req.query.longitude;
  const year = req.query.year;
  const month = req.query.month;
  const day = req.query.day;
  const gribFile = req.query.grib_file;

  // Validate input parameters
  if (!latitude ||!longitude ||!year ||!month ||!day ||!gribFile) {
    res.status(400).send('Invalid request');
    return;
  }

  // Connect to the database and execute a query to find the maximum temperature
  dbConnection.getConnection((err, connection) => {
    if (err) {
      res.status(500).send('Error connecting to database');
      return;
    }

    try {
      connection.query('SELECT MAX(Temperature) AS max_temperature FROM your_table WHERE Latitude =? AND Longitude =? AND Year =? AND Month =? AND Day =? AND GribFile =?', [latitude, longitude, year, month, day, gribFile], (err, results) => {
        if (err) {
          res.status(500).send('Error executing query');
          return;
        }

        const maxTemperature = results[0].max_temperature;

        if (!maxTemperature) {
          res.status(404).send('No temperature found for the given location and grib file');
        } else {
          res.send(maxTemperature);
        }
      });
    } finally {
      connection.release();
    }
  });
});

// Start the server
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
