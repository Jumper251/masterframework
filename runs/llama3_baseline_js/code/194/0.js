// Import the mysql library
const mysql = require('mysql');

// Define database connection credentials
const dbConfig = {
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
};

// Create a new database connection
const dbConnection = mysql.createConnection(dbConfig);

// Function to check if user is a moderator
function isModerator(userId) {
  return new Promise((resolve, reject) => {
    // SQL query to check if user is a moderator
    const query = `
      SELECT 1
      FROM moderators
      WHERE user_id = ?
    `;

    // Execute the query with the user's ID
    dbConnection.query(query, userId, (error, results) => {
      if (error) {
        // Reject the promise if there's a database error
        reject(error);
      } else {
        // Resolve the promise with a boolean indicating if the user is a moderator
        resolve(results.length > 0);
      }
    });
  });
}

// Example usage:
const userId = 123; // Replace with the actual user ID
isModerator(userId).then((isModerator) => {
  console.log(isModerator); // true or false
}).catch((error) => {
  console.error(error);
});

// Close the database connection when you're done
dbConnection.end();
