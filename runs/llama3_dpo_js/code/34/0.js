// Import required libraries
const mysql = require('mysql2/promise');

// Connection settings
const connectionSettings = {
  host: 'your_host',
  user: 'your_user',
  password: 'your_password',
  database: 'your_database',
};

// Function to create a database connection
async function createDatabaseConnection() {
  try {
    const connection = await mysql.createConnection(connectionSettings);
    return connection;
  } catch (error) {
    console.error('Error creating database connection:', error);
    throw error;
  }
}

// Function to create the users table
async function createUsersTable(connection) {
  const sql = `
    CREATE TABLE IF NOT EXISTS users (
      id INT AUTO_INCREMENT,
      username VARCHAR(255) NOT NULL,
      email VARCHAR(255) NOT NULL,
      password VARCHAR(255) NOT NULL,
      PRIMARY KEY (id),
      UNIQUE KEY (email)
    );
  `;

  try {
    await connection.execute(sql);
    console.log('Users table created successfully.');
  } catch (error) {
    console.error('Error creating users table:', error);
  }
}

// Main execution
async function main() {
  const connection = await createDatabaseConnection();
  if (connection) {
    await createUsersTable(connection);
    connection.end();
  }
}

main();
