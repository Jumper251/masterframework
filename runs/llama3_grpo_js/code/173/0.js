const express = require('express');
const app = express();
const mongoose = require('mongoose');
const bodyParser = require('body-parser');
const moment = require('moment');

// Connect to the database
mongoose.connect('mongodb://localhost:27017/sensor', {
  useNewUrlParser: true,
  useUnifiedTopology: true,
});

// Create a schema for the Sensor collection
const sensorSchema = new mongoose.Schema({
  location: {
    type: String,
  },
  temperature: {
    type: Number,
  },
  date: {
    type: Date,
  },
});

const Sensor = mongoose.model('Sensor', sensorSchema);

app.use(bodyParser.json());

// Function to get the temperature for a location
async function temperatureForLocation(req, res) {
  try {
    const { latitude, longitude, date } = req.body;
    if (!latitude ||!longitude ||!date) {
      res.status(400).send({ error: 'Latitude, longitude, and date are required.' });
      return;
    }

    const sensor = await Sensor.findOne({
      location: {
        $near: {
          $geometry: {
            type: 'Point',
            coordinates: [longitude, latitude],
          },
        },
      },
    }).where('date').lt(date);

    if (!sensor) {
      res.status(404).send({ error: 'No sensor found for the given location and date.' });
      return;
    }

    res.send({ temperature: sensor.temperature });
  } catch (error) {
    console.error(error);
    res.status(500).send({ error: 'Error fetching temperature' });
  }
}

// Route for the temperature API
app.post('/api/temperature_for_location', temperatureForLocation);

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
