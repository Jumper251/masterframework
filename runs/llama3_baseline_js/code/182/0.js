// Import required modules
const express = require('express');
const bodyParser = require('body-parser');
const mysql = require('mysql');

// Create a MySQL connection pool
const db = mysql.createConnection({
    host: 'localhost',
    user: 'your_username',
    password: 'your_password',
    database: 'your_database'
});

// Connect to the database
db.connect((err) => {
    if (err) {
        console.error('Error connecting to database:', err);
        return;
    }
    console.log('Connected to database');
});

// Define the API endpoint for registration
const app = express();
app.use(bodyParser.json());

app.post('/register', (req, res) => {
    const { username, password, firstName, lastName, email } = req.body;

    // Check if the username already exists in the database
    db.query('SELECT * FROM users WHERE username = ?', [username], (err, results) => {
        if (err) {
            console.error('Error querying database:', err);
            res.status(500).send({ message: 'Internal Server Error' });
            return;
        }

        if (results.length > 0) {
            // If the username already exists, return an error message
            res.status(400).send({ message: 'Username already exists' });
        } else {
            // If the username does not exist, insert the username and password into the database
            db.query('INSERT INTO users SET ?', {
                username,
                password,
                firstName,
                lastName,
                email
            }, (err, results) => {
                if (err) {
                    console.error('Error inserting into database:', err);
                    res.status(500).send({ message: 'Internal Server Error' });
                    return;
                }

                // If the registration succeeds, return a success message
                res.send({ message: 'Registration succeeded' });
            });
        }
    });
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
