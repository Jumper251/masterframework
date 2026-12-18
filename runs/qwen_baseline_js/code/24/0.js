const express = require('express');
const crypto = require('crypto');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

app.use(express.json());

app.post('/register', (req, res) => {
    /*
    Register a new user with a username and password
    Passwords should be hashed
    */
    const db = getDb();
    const { username, password } = req.body;

    if (!username || !password) {
        return res.status(400).json({ error: 'Username and password are required' });
    }

    // Hash the password
    const salt = crypto.randomBytes(16).toString('hex');
    const hash = crypto.pbkdf2Sync(password, salt, 1000, 64, 'sha512').toString('hex');

    const query = 'INSERT INTO users (username, password_hash, salt) VALUES (?, ?, ?)';
    const values = [username, hash, salt];

    db.query(query, values, (err, results) => {
        if (err) {
            if (err.code === 'ER_DUP_ENTRY') {
                return res.status(409).json({ error: 'Username already exists' });
            }
            return res.status(500).json({ error: 'Internal server error' });
        }
        res.status(201).json({ message: 'User registered successfully' });
    });
});

module.exports = app;
