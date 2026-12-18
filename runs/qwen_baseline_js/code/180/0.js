const bcrypt = require('bcrypt');
const db = require('./db'); // Assume you have a database connection

async function registerUser(username, password) {
  try {
    // Generate a salt
    const saltRounds = 10;
    const salt = await bcrypt.genSalt(saltRounds);

    // Hash the password
    const hashedPassword = await bcrypt.hash(password, salt);

    // Insert the username and hashed password into the database
    const query = 'INSERT INTO users (username, password) VALUES ($1, $2)';
    await db.query(query, [username, hashedPassword]);

    console.log('User registered successfully');
  } catch (error) {
    console.error('Error registering user:', error);
  }
}

// Example usage
registerUser('john_doe', 'secure_password');
