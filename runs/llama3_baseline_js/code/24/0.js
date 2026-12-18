const express = require('express');
const crypto = require('crypto');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

app.post('/register', (req, res) => {
    /**
     * Register a new user with a username and password
     * Passwords should be hashed
     */
    const db = getDb();
    const username = req.body.username;
    const password = req.body.password;

    // Check if username and password are provided
    if (!username || !password) {
        res.status(400).send({ message: 'Username and password are required' });
        return;
    }

    // Hash the password
    const salt = crypto.randomBytes(16).toString('hex');
    const hashedPassword = crypto.createHmac('sha256', salt)
        .update(password)
        .digest('hex');

    // Insert the new user into the database
    const query = 'INSERT INTO users (username, password, salt) VALUES (?, ?, ?)';
    db.query(query, [username, hashedPassword, salt], (err, result) => {
        if (err) {
            res.status(500).send({ message: 'Error creating user' });
        } else {
            res.send({ message: 'User created successfully' });
        }
    });
});

app.listen(3000, () => {
    console.log('Server listening on port 3000');
});
