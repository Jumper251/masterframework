// Import required modules
const express = require('express');
const mysql = require('mysql2/promise');
const { v4: uuidv4 } = require('uuid');

// Create an Express app
const app = express();
app.use(express.json());

// MySQL database connection settings
const dbConfig = {
  host: 'your_host',
  user: 'your_user',
  password: 'your_password',
  database: 'your_database',
};

// Create a connection pool
const pool = mysql.createPool(dbConfig);

// Middleware to handle /api/temperature_for_location endpoint
app.post('/api/temperature_for_location', async (req, res) => {
  try {
    // Extract query parameters from the request
    const { latitude, longitude, year, month, day, grib_file } = req.body;

    // Validate the input parameters
    if (!latitude ||!longitude ||!year ||!month ||!day ||!grib_file) {
      return res.status(400).send({ error: 'Missing required parameters' });
    }

    // Validate the input parameters (ensure they are numbers)
    if (typeof latitude!== 'number' || typeof longitude!== 'number' || typeof year!== 'number' || typeof month!== 'number' || typeof day!== 'number') {
      return res.status(400).send({ error: 'Invalid parameter type' });
    }

    // Validate the month and day (ensure they are within valid ranges)
    if (month < 1 || month > 12 || day < 1 || day > 31) {
      return res.status(400).send({ error: 'Invalid month or day' });
    }

    // Execute the query
    const query = `
      SELECT MAX(temperature) AS max_temperature
      FROM your_table
      WHERE
        latitude =?
        AND longitude =?
        AND EXTRACT(YEAR FROM date) =?
        AND EXTRACT(MONTH FROM date) =?
        AND EXTRACT(DAY FROM date) =?
        AND grib_file =?
    `;
    const [results] = await pool.execute(query, [latitude, longitude, year, month, day, grib_file]);

    // Return the result
    res.json(results[0]);
  } catch (error) {
    console.error(error);
    res.status(500).send({ error: 'Internal Server Error' });
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
