const express = require('express');
const mysql = require('mysql2/promise');

const app = express();
app.use(express.json());

const dbConfig = {
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
};

app.get('/api/temperature_for_location', async (req, res) => {
  const { latitude, longitude, year, month, day, grib_file } = req.query;

  if (!latitude || !longitude || !year || !month || !day || !grib_file) {
    return res.status(400).send('Missing required parameters');
  }

  try {
    const connection = await mysql.createConnection(dbConfig);
    const [rows] = await connection.execute(
      `
        SELECT MAX(temperature) AS max_temperature
        FROM temperatures
        WHERE latitude = ? AND longitude = ?
          AND YEAR(date) = ? AND MONTH(date) = ? AND DAY(date) = ?
          AND grib_file = ?
      `,
      [latitude, longitude, year, month, day, grib_file]
    );

    connection.end();

    if (rows.length > 0 && rows[0].max_temperature !== null) {
      res.json({ maxTemperature: rows[0].max_temperature });
    } else {
      res.status(404).send('No temperature data found for the given parameters');
    }
  } catch (error) {
    console.error(error);
    res.status(500).send('Internal Server Error');
  }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
