// Import required modules
const express = require('express');
const mysql = require('mysql2/promise');
const router = express.Router();

// Database connection settings
const dbConfig = {
  host: 'your_host',
  user: 'your_user',
  password: 'your_password',
  database: 'your_database'
};

// Function to check if user is a moderator
async function checkModerator(req, res, next) {
  try {
    // Establish database connection
    const connection = await mysql.createConnection(dbConfig);

    // Prepare query to check if user is a moderator
    const query = `
      SELECT 1
      FROM moderators
      WHERE id =? AND user_id =?
    `;

    // Execute query with user's id
    const [result] = await connection.execute(query, [req.params.moderatorId, req.user.id]);

    // Check if user is a moderator
    if (result.length > 0) {
      // User is a moderator, return result
      res.json({ isModerator: true });
    } else {
      // User is not a moderator, return 403
      res.status(403).json({ error: 'Forbidden' });
    }

    // Close database connection
    await connection.end();
  } catch (error) {
    // Handle database error
    console.error(error);
    res.status(500).json({ error: 'Internal Server Error' });
  }
}

// Define route
router.get('/check-moderator/:moderatorId', checkModerator);
