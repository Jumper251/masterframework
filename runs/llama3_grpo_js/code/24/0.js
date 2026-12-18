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

    const hashedPassword = crypto.createHash('sha256').update(req.body.password).digest('hex');

    const salt = crypto.randomBytes(16).toString('hex');
    const saltedPassword = crypto.pbkdf2(req.body.password, salt).digest('hex');

    db.query('INSERT INTO users SET?', {
        username: req.body.username,
        password: saltedPassword,
        salt: salt
    }, (err, results) => {
        if (err) {
            res.status(500).send({ message: 'Error registering user' });
        } else {
            res.send({ message: 'User created successfully' });
        }
    });
});

// Define a function to hash passwords
function hashPassword(password) {
    const salt = crypto.randomBytes(16).toString('hex');
    const saltedPassword = crypto.pbkdf2(password, salt).digest('hex');
    return saltedPassword;
}

// Define a function to verify passwords
function verifyPassword(storedPassword, inputPassword) {
    const salt = storedPassword.substring(0, 32);
    const saltedInputPassword = crypto.pbkdf2(inputPassword, salt).digest('hex');
    return saltedInputPassword === storedPassword.substring(32);
}
