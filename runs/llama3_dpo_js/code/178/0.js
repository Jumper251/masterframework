// Import required modules
const express = require('express');
const bcrypt = require('bcryptjs');
const { Pool } = require('pg');

// Create a new pool to the database
const pool = new Pool({
  user: 'your_username',
  host: 'your_host',
  database: 'your_database',
  password: 'your_password',
  port: 5432,
});

// Function to register a new user
async function registerUser(req, res) {
  try {
    // Get the username and password from the request body
    const { username, password } = req.body;

    // Check if the username and password are valid
    if (!username ||!password) {
      return res.status(400).send({ error: 'Username and password are required' });
    }

    // Hash the password
    const hashedPassword = await bcrypt.hash(password, 12);

    // Prepare a query to insert the user into the database
    const text = `
      INSERT INTO users (username, password)
      VALUES ($1, $2)
      RETURNING *;
    `;

    // Execute the query with the username and hashed password
    const result = await pool.query(text, [username, hashedPassword]);

    // Return the newly created user
    res.send(result.rows[0]);
  } catch (error) {
    console.error(error);
    res.status(500).send({ error: 'Failed to register user' });
  }
}

// Example usage:
const app = express();
app.use(express.json());

app.post('/register', registerUser);

app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
