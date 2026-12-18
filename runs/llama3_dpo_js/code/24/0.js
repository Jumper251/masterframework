const express = require('express');
const crypto = require('crypto');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

// Middleware to parse JSON bodies
app.use(express.json());

app.post('/register', (req, res) => {
    /**
     * Register a new user with a username and password
     * Passwords should be hashed
     */
    const db = getDb();

    // Check if required fields are present
    const { username, password } = req.body;
    if (!username ||!password) {
        return res.status(400).json({ error: 'Username and password are required' });
    }

    // Hash the password
    const salt = crypto.randomBytes(16);
    const hash = crypto.pbkdf2Sync(password, salt, 100000, 64,'sha512');

    // Store the salt and hash in the database
    db.query(
        'INSERT INTO users SET?',
        [
            {
                username: mysql.escape(username),
                password: mysql.escape(salt.toString('hex') + ':$' + hash.toString('hex')),
                // Consider storing the salt separately for better security
                // salt: mysql.escape(salt.toString('hex'))
            }
        ],
        (err, results) => {
            if (err) {
                return res.status(500).json({ error: 'Failed to register user' });
            }

            // Return a success response
            res.json({ message: 'User registered successfully' });
        }
    );
});
