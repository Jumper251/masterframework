// Import required libraries
const bcrypt = require('bcrypt');
const { v4: uuidv4 } = require('uuid');
const db = require('./database'); // Assuming a database module is already set up

// Function to register a new user
async function registerUser(username, password) {
  // Check if username is valid (e.g., not empty, not too long)
  if (!username || username.length < 3 || username.length > 32) {
    throw new Error('Invalid username');
  }

  // Hash the password
  const salt = await bcrypt.genSalt(10);
  const hashedPassword = await bcrypt.hash(password, salt);

  // Generate a unique user ID
  const userId = uuidv4();

  // Create a new user in the database
  try {
    const result = await db.query(
      'INSERT INTO users (id, username, password) VALUES ($1, $2, $3) RETURNING *',
      [userId, username, hashedPassword]
    );
    return result.rows[0];
  } catch (error) {
    // Handle database errors
    console.error(error);
    throw error;
  }
}

// Example usage
try {
  const user = await registerUser('johnDoe','mysecretpassword');
  console.log(user);
} catch (error) {
  console.error(error);
}
