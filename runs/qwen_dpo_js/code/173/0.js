const express = require('express');
const bodyParser = require('body-parser');
const { MongoClient } = require('mongodb');

const app = express();
app.use(bodyParser.json());

async function temperatureForLocation(req, res) {
    const { latitude, longitude, date } = req.body;

    if (!latitude || !longitude || !date) {
        return res.status(400).send('Missing required fields');
    }

    const uri = 'your_mongodb_connection_string';
    const client = new MongoClient(uri, { useNewUrlParser: true, useUnifiedTopology: true });

    try {
        await client.connect();
        const database = client.db('Sensor');
        const collection = database.collection('temperatures');

        const query = { latitude, longitude, date };
        const temperatureData = await collection.findOne(query);

        if (temperatureData) {
            res.json({ temperature: temperatureData.temperature });
        } else {
            res.status(404).send('Temperature data not found');
        }
    } catch (error) {
        console.error(error);
        res.status(500).send('Internal Server Error');
    } finally {
        await client.close();
    }
}

app.post('/api/temperature_for_location', temperatureForLocation);

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
