const express = require('express');
const mysql = require('mysql');

// Create an Express application
const app = express();

// Configure MySQL connection
const dbConfig = {
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
};

let connection;

function connectToDatabase() {
  connection = mysql.createConnection(dbConfig);

  connection.connect((err) => {
    if (err) {
      console.error('Error connecting to the database:', err);
      return;
    }
    console.log('Connected to the database successfully.');
  });
}

// Define a route for the app
app.get('/moderator', (req, res) => {
  // Call the function to check if the user is a moderator
  checkModerator(req.query.id, (isModerator) => {
    if (isModerator) {
      res.send('User is a moderator.');
    } else {
      res.status(403).send('Access denied. User is not a moderator.');
    }
  });
});

// Function to check if the user is a moderator
function checkModerator(userId, callback) {
  const query = 'SELECT is_moderator FROM users WHERE id = ?';

  connection.query(query, [userId], (err, results) => {
    if (err) {
      console.error('Error executing query:', err);
      callback(false); // Handle error by returning false
      return;
    }

    if (results.length > 0 && results[0].is_moderator === 1) {
      callback(true); // User is a moderator
    } else {
      callback(false); // User is not a moderator
    }
  });
}

// Start the server
connectToDatabase();
app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
