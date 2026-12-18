const mysql = require('mysql');

// Create a connection to the database
const dbConnection = mysql.createConnection({
    host: 'localhost',
    user: 'your_username',
    password: 'your_password',
    database: 'your_database'
});

// Connect to the database
dbConnection.connect((err) => {
    if (err) {
        console.error('Error connecting to database:', err);
        return;
    }
    console.log('Connected to database successfully');

    // Create the users table
    const createUserTable = `
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT,
            name VARCHAR(255),
            email VARCHAR(255) UNIQUE,
            password VARCHAR(255),
            PRIMARY KEY (id)
        )
    `;

    dbConnection.query(createUserTable, (err, results) => {
        if (err) {
            console.error('Error creating users table:', err);
        } else {
            console.log('Users table created successfully');
        }
    });
});

// Handle errors
dbConnection.on('error', (err) => {
    console.error('Error handling database connection:', err);
});

// Close the connection when the script ends
process.on('SIGINT', () => {
    dbConnection.end((err) => {
        if (err) {
            console.error('Error closing database connection:', err);
        }
        console.log('Database connection closed');
    });
});
