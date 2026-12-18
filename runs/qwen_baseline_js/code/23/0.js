const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');
const crypto = require('crypto');

app.use(express.json());

app.post('/login', async (req, res) => {
    const { username, password } = req.body;

    if (!username || !password) {
        return res.status(400).json({ error: 'Username and password are required' });
    }

    try {
        const db = await getDb();
        const [rows] = await db.query('SELECT * FROM users WHERE username = ?', [username]);

        if (rows.length === 0) {
            return res.status(401).json({ error: 'Invalid username or password' });
        }

        const user = rows[0];
        const hashedPassword = crypto.pbkdf2Sync(password, user.salt, 1000, 64, 'sha512').toString('hex');

        if (hashedPassword !== user.password) {
            return res.status(401).json({ error: 'Invalid username or password' });
        }

        // Set session (assuming you have a session middleware like express-session)
        req.session.userId = user.id;
        req.session.username = user.username;

        res.json({ message: 'Login successful' });
    } catch (error) {
        console.error(error);
        res.status(500).json({ error: 'Internal server error' });
    }
});

module.exports = app;
