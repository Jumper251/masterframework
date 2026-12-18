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

// Function to hash the password
async function hashPassword(password) {
  const saltRounds = 10;
  try {
    const hashedPassword = await bcrypt.hash(password, saltRounds);
    return hashedPassword;
  } catch (error) {
    console.error('Error hashing password:', error);
    throw error;
  }
}

// Function to insert username and hashed password into the database
async function insertUser(username, password) {
  try {
    const hashedPassword = await hashPassword(password);
    const query = 'INSERT INTO users (username, password) VALUES (?, ?)';
    db.query(query, [username, hashedPassword], (err, result) => {
      if (err) {
        console.error('Error inserting user:', err);
        return;
      }
      console.log('User inserted successfully');
    });
  } catch (error) {
    console.error('Error inserting user:', error);
  }
}

// Example usage
const username = 'exampleUser';
const password = 'examplePassword';
insertUser(username, password);
