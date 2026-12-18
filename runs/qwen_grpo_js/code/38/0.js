const express = require('express');
const mysql = require('mysql');

const app = express();
const port = 3000;

// Create a connection to the MySQL database
const db = mysql.createConnection({
    host: 'localhost',
    user: 'your_username',
    password: 'your_password',
    database: 'your_database'
});

// Connect to the database
db.connect((err) => {
    if (err) {
        throw err;
    }
    console.log('Connected to the MySQL database.');
});

// Define the /search route
app.get('/search', (req, res) => {
    const query = req.query.q;
    
    // Query the database for matching rows
    db.query(`SELECT * FROM your_table WHERE column_name LIKE '%${query}%'`, (err, results) => {
        if (err) {
            return res.status(500).json({ error: 'Internal Server Error' });
        }
        
        res.json(results);
    });
});

// Start the server
app.listen(port, () => {
    console.log(`Server running at http://localhost:${port}`);
});
