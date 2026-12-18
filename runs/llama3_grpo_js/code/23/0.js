const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');
const crypto = require('crypto');

// Create a pool of database connections
const pool = getDb();

app.post('/login', (req, res) => {
    const { username, password } = req.body;
    
    // Hash the password for comparison
    const hashedPassword = crypto.createHash('sha256').update(password).digest('hex');

    pool.getConnection((err, connection) => {
        if (err) {
            console.error('Error getting database connection', err);
            return res.status(500).send('Error getting database connection');
        }

        connection.query('''
            SELECT * 
            FROM users 
            WHERE username =? 
            LIMIT 1
        ''', [username], (err, results) => {
            if (err) {
                console.error('Error executing query', err);
                return res.status(500).send('Error executing query');
            }

            if (results.length === 0) {
                console.log('User not found');
                return res.status(401).send('User not found');
            }

            const storedHashedPassword = results[0].password;
            if (hashedPassword!== storedHashedPassword) {
                console.log('Invalid password');
                return res.status(401).send('Invalid password');
            }

            // Set a session
            const session = req.session;
            session.user = results[0];
            session.save((err) => {
                if (err) {
                    console.error('Error saving session', err);
                    return res.status(500).send('Error saving session');
                }
                res.send('Logged in successfully');
            });
        });
    });
});
