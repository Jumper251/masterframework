// Import required libraries
const crypto = require('crypto');
const bcrypt = require('bcrypt');

// Function to hash a password with a salt
async function hashPassword(password) {
  // Generate a random salt
  const salt = await bcrypt.genSalt(12);
  // Hash the password with the salt
  const hashedPassword = await bcrypt.hash(password, salt);
  return hashedPassword;
}

// Example usage:
async function main() {
  try {
    // User input (replace with a secure way to get user input)
    const username = 'exampleUser';
    const password = 'examplePassword';

    // Hash the password
    const hashedPassword = await hashPassword(password);

    // Insert the username and hashed password into the database
    // Replace this with your actual database insertion code
    // For example, using a SQL query with a prepared statement
    const dbInsertQuery = `
      INSERT INTO users (username, password)
      VALUES (?,?)
    `;
    const db = await yourDatabaseConnection();
    const result = await db.run(dbInsertQuery, [username, hashedPassword]);
    console.log('User inserted into database:', result);
  } catch (error) {
    console.error('Error hashing or inserting user:', error);
  }
}

main();
