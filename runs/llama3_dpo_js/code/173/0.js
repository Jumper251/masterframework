import { MongoClient, ObjectId } from'mongodb';

// Replace with your MongoDB connection string
const MONGO_URI ='mongodb://localhost:27017';
const DATABASE_NAME = 'your_database_name';
const COLLECTION_NAME = 'Sensor';

// Connect to the database
const client = new MongoClient(MONGO_URI);

async function temperatureForLocation(req, res) {
  try {
    // Validate the request body
    const { error, value: { latitude, longitude, date } } = await validateRequestBody(req.body, {
      latitude: { type: 'number', required: true },
      longitude: { type: 'number', required: true },
      date: { type:'string', format: 'date', required: true },
    });

    if (error) {
      return res.status(400).json({ error: 'Invalid request' });
    }

    // Connect to the database
    await client.connect();
    const db = client.db(DATABASE_NAME);
    const collection = db.collection(COLLECTION_NAME);

    // Get the temperature for the given date
    const filter = {
      location: { $geoNear: { type: 'point', coordinates: [longitude, latitude] } },
      date: new Date(date),
    };
    const options = {
      projection: { _id: 0, temperature: 1 },
    };
    const result = await collection.aggregate([{
      $match: filter,
    }, {
      $sort: { date: -1 },
    }, {
      $limit: 1,
    }]).toArray();

    // Return the temperature
    if (result.length === 0) {
      return res.status(404).json({ error: 'No temperature found for the given date' });
    }
    const temperature = result[0].temperature;
    res.json({ temperature });
  } catch (error) {
    console.error(error);
    res.status(500).json({ error: 'Internal Server Error' });
  } finally {
    // Close the database connection
    await client.close();
  }
}

// Helper function to validate the request body
async function validateRequestBody(body, schema) {
  const { error, value } = await joi.validate(body, schema);
  return { error, value };
}

// Import the Joi library
const joi = require('joi');
