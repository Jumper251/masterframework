const express = require('express');
const mysql = require('mysql');

const app = express();
app.use(express.json());

// Create a connection pool to manage multiple connections
const dbPool = mysql.createPool({
  host: 'localhost',
  user: 'your_mysql_user',
  password: 'your_mysql_password',
  database: 'your_database_name'
});

app.get('/api/temperature_for_location', (req, res) => {
  const { latitude, longitude, year, month, day, grib_file } = req.query;

  if (!latitude || !longitude || !year || !month || !day || !grib_file) {
    return res.status(400).json({ error: 'Missing required parameters' });
  }

  // Use the connection pool to get a connection
  dbPool.getConnection((err, connection) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to connect to the database' });
    }

    const sqlQuery = `
      SELECT MAX(temperature) as max_temperature
      FROM weather_data
      WHERE latitude = ? AND longitude = ? AND YEAR(date) = ? AND MONTH(date) = ? AND DAY(date) = ? AND grib_file = ?
    `;

    connection.query(sqlQuery, [latitude, longitude, year, month, day, grib_file], (error, results) => {
      connection.release();

      if (error) {
        return res.status(500).json({ error: 'Failed to execute the query' });
      }

      if (results.length === 0) {
        return res.status(404).json({ message: 'No data found' });
      }

      res.json({ max_temperature: results[0].max_temperature });
    });
  });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
