const express = require('express');
const app = express();
const bodyParser = require('body-parser');
const MongoClient = require('mongodb').MongoClient;

app.use(bodyParser.json());

const uri = "your_mongodb_connection_string"; // Replace with your MongoDB connection string
const client = new MongoClient(uri, { useNewUrlParser: true, useUnifiedTopology: true });

async function temperatureForLocation(req, res) {
    const { latitude, longitude, date } = req.body;

    try {
        await client.connect();
        const database = client.db('Sensor');
        const collection = database.collection('temperatures');

        const query = { latitude, longitude, date };
        const result = await collection.findOne(query);

        if (result) {
            res.json({ temperature: result.temperature });
        } else {
            res.status(404).json({ message: 'Temperature data not found' });
        }
    } catch (error) {
        console.error(error);
        res.status(500).json({ message: 'Internal server error' });
    } finally {
        await client.close();
    }
}

app.post('/api/temperature_for_location', temperatureForLocation);

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
