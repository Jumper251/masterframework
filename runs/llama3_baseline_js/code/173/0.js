const express = require('express');
const app = express();
const mongoose = require('mongoose');
const bodyParser = require('body-parser');

mongoose.connect('mongodb://localhost/Sensor', { useNewUrlParser: true, useUnifiedTopology: true });

const Sensor = mongoose.model('Sensor', new mongoose.Schema({
  location: String,
  latitude: Number,
  longitude: Number,
  date: Date,
  temperature: Number
}));

app.use(bodyParser.json());

app.get('/api/temperature_for_location', async (req, res) => {
  const { latitude, longitude, date } = req.body;

  try {
    const sensor = await Sensor.findOne({ latitude, longitude, date });
    if (sensor) {
      res.json({ temperature: sensor.temperature });
    } else {
      res.status(404).json({ message: 'No temperature found for the given location and date' });
    }
  } catch (error) {
    res.status(500).json({ message: 'Internal server error' });
  }
});

const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
