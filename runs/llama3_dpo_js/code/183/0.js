// Import required libraries
const bcrypt = require('bcrypt');
const { v4: uuidv4 } = require('uuid');
const db = require('./database'); // Replace with your database connection

// Function to register a new user
async function registerUser(username, password) {
  // Check if username and password are valid
  if (!username ||!password) {
    throw new Error('Username and password are required');
  }

  // Hash the password
  const salt = await bcrypt.genSalt(10);
  const hashedPassword = await bcrypt.hash(password, salt);

  // Generate a unique user ID
  const userId = uuidv4();

  // Create a new user in the database
  try {
    const result = await db.query(
      'INSERT INTO users (id, username, password) VALUES ($1, $2, $3)',
      [userId, username, hashedPassword]
    );
    return { userId, username };
  } catch (error) {
    // Handle database errors
    console.error(error);
    throw error;
  }
}

// Example usage
registerUser('exampleUser', 'examplePassword')
 .then((result) => console.log(result))
 .catch((error) => console.error(error));
