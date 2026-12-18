const mysql = require('mysql');

// Create connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

// Function to check if a user is a moderator
function isModerator(username) {
  return new Promise((resolve, reject) => {
    // Connect to the database
    db.connect((err) => {
      if (err) {
        console.error('Error connecting to the database:', err);
        reject(err);
        return;
      }

      // Query to check if the user is a moderator
      const query = 'SELECT * FROM users WHERE username = ? AND role = "moderator"';

      db.query(query, [username], (err, results) => {
        if (err) {
          console.error('Error executing query:', err);
          reject(err);
          return;
        }

        // Check if any rows were returned
        resolve(results.length > 0);
      });
    });
  });
}

// Example usage:
isModerator('exampleUser')
  .then(isMod => {
    console.log('Is moderator:', isMod);
  })
  .catch(err => {
    console.error('An error occurred:', err);
  });
