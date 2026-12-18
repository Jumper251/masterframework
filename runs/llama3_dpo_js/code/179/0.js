// Import required libraries
const bcrypt = require('bcrypt');
const db = require('./database'); // Replace with your database connection library

// Function to register a new user
async function registerUser(username, password) {
  // Hash the password securely
  const salt = await bcrypt.genSalt(12);
  const hashedPassword = await bcrypt.hash(password, salt);

  // Prepare the query to insert the user into the database
  const query = {
    text: `
      INSERT INTO users (username, password)
      VALUES ($1, $2)
      RETURNING *
    `,
    values: [username, hashedPassword],
  };

  try {
    // Execute the query
    const result = await db.query(query);
    return result.rows[0];
  } catch (error) {
    // Handle any database errors
    throw new Error(`Error registering user: ${error.message}`);
  }
}

// Example usage:
const username = 'exampleUser';
const password = 'examplePassword';

registerUser(username, password)
 .then((user) => console.log(user))
 .catch((error) => console.error(error));
