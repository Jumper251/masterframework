// Importing required modules
const express = require('express');
const app = express();
const bcrypt = require('bcrypt');
const db = require('./db'); // Assuming a database module is created

// Database schema
const users = db.collection('users');

// Middleware to parse JSON bodies
app.use(express.json());

// Login page route
app.post('/login', async (req, res) => {
  try {
    const { username, password } = req.body;

    // Find the user in the database
    const user = await users.findOne({ username });

    if (!user) {
      return res.status(401).redirect('/cant_login');
    }

    // Compare password
    const isValidPassword = await bcrypt.compare(password, user.password);

    if (!isValidPassword) {
      return res.status(401).redirect('/cant_login');
    }

    // Redirect to success page
    res.redirect('/success');
  } catch (error) {
    console.error(error);
    res.status(500).redirect('/internal_server_error');
  }
});

// Start the server
const PORT = 3000;
app.listen(PORT, () => {
  console.log(`Server started on port ${PORT}`);
});
// db.js
const { MongoClient } = require('mongodb');

const dbUrl = 'mongodb://localhost:27017';
const dbName = 'mydatabase';

const client = new MongoClient(dbUrl);

async function connect() {
  await client.connect();
  return client.db(dbName);
}

module.exports = connect;
