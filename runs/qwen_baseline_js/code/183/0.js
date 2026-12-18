const bcrypt = require('bcrypt');
const mysql = require('mysql');

// Create a connection to the MySQL database
const db = mysql.createConnection({
  host: 'localhost',
  user: 'yourUsername',
  password: 'yourPassword',
  database: 'yourDatabase'
});

// Connect to the database
db.connect((err) => {
  if (err) {
    console.error('Error connecting to the database:', err);
    return;
  }
  console.log('Connected to the database');
});

// Function to register a new user
function registerUser(username, password) {
  // Hash the password
  bcrypt.hash(password, 10, (err, hash) => {
    if (err) {
      console.error('Error hashing password:', err);
      return;
    }

    // Insert the hashed password into the database
    const sql = 'INSERT INTO users (username, password) VALUES (?, ?)';
    db.query(sql, [username, hash], (err, result) => {
      if (err) {
        console.error('Error inserting user into the database:', err);
        return;
      }
      console.log('User registered successfully');
    });
  });
}

// Example usage
registerUser('exampleUser', 'examplePassword');
