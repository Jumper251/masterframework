// Import required libraries
const express = require('express');
const bcrypt = require('bcrypt');
const mysql = require('mysql');
const jwt = require('jsonwebtoken');
const router = express.Router();

// Create a connection to the database
const db = mysql.createConnection({
    host: 'localhost',
    user: 'username',
    password: 'password',
    database: 'database'
});

router.post('/register', (req, res) => {
    const { username, password } = req.body;

    // Validate input
    if (!username ||!password) {
        return res.status(400).json({ error: 'Username and password are required.' });
    }

    // Hash password
    const saltRounds = 10;
    const salt = bcrypt.genSaltSync(saltRounds);
    const hashedPassword = bcrypt.hashSync(password, salt);

    // Create a query to insert user into database
    const query = "INSERT INTO users (username, password) VALUES (?,?)";
    db.query(query, [username, hashedPassword], (err, results) => {
        if (err) {
            return res.status(500).json({ error: 'Error creating user.' });
        }

        // Generate JWT token
        const token = jwt.sign({ username },'secret_key', { expiresIn: '1h' });

        // Return JWT token
        res.json({ token });
    });
});

// Start the server
const app = express();
app.use(router);
app.listen(3000, () => {
    console.log('Server started on port 3000');
});
