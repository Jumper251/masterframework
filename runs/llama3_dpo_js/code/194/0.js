// Import the required modules
const { Pool } = require('pg');
const { NAMESPACE } = require('sequelize');

// Replace with your actual database credentials
const dbHost = 'localhost';
const dbPort = 5432;
const dbUser = 'your_username';
const dbPassword = 'your_password';
const dbName = 'your_database';

// Create a new PostgreSQL pool
const pool = new Pool({
  host: dbHost,
  port: dbPort,
  user: dbUser,
  password: dbPassword,
  database: dbName,
  ssl: {
    rejectUnauthorized: false, // Set to true for production
  },
});

// Function to check if the user is a moderator
async function isModerator(userId) {
  try {
    // Query to check if the user is a moderator
    const result = await pool.query(`
      SELECT EXISTS (
        SELECT 1
        FROM moderators
        WHERE user_id = $1
      );
    `, [userId]);

    // Return true if the user is a moderator, false otherwise
    return result.rows[0].exists;
  } catch (error) {
    // Handle any errors that occur during the query
    console.error('Error checking if user is a moderator:', error);
    return false;
  } finally {
    // Release the client back to the pool
    await pool.end();
  }
}
