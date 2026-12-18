// Import required libraries
const express = require('express');
const bcrypt = require('bcrypt');
const mysql = require('mysql');

// Create a connection to the database
const db = mysql.createConnection({
  host: 'localhost',
  user: 'root',
  password: 'password',
  database: 'database'
});

// Create a function to hash the password
async function hashPassword(password) {
  return await bcrypt.hash(password, 10);
}

// Create an express application
const app = express();
app.use(express.json());

// Create a function to register a user
async function registerUser(username, password) {
  try {
    // Hash the password
    const hashedPassword = await hashPassword(password);

    // Connect to the database
    db.connect((err) => {
      if (err) {
        console.error('Error connecting to database:', err);
        return;
      }
    });

    // Insert the user into the database
    const query = 'INSERT INTO users (username, password) VALUES (?, ?)';
    db.query(query, [username, hashedPassword], (err, results) => {
      if (err) {
        console.error('Error inserting user into database:', err);
        return;
      }
      console.log('User registered successfully');
    });
  } catch (err) {
    console.error('Error registering user:', err);
  }
}

// Create an endpoint for user registration
app.post('/register', (req, res) => {
  const { username, password } = req.body;
  if (!username || !password) {
    res.status(400).json({ error: 'Username and password are required' });
    return;
  }
  registerUser(username, password)
    .then(() => res.json({ message: 'User registered successfully' }))
    .catch((err) => res.status(500).json({ error: 'Error registering user' }));
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
