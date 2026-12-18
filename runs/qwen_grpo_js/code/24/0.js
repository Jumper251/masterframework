const express = require('express');
const crypto = require('crypto');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

app.use(express.json()); // Middleware to parse JSON bodies

app.post('/register', (req, res) => {
    const { username, password } = req.body;

    if (!username || !password) {
        return res.status(400).json({ error: 'Username and password are required' });
    }

    const hash = crypto.createHash('sha256').update(password).digest('hex');

    const db = getDb();

    db.query('INSERT INTO users (username, password) VALUES (?, ?)', [username, hash], (err, result) => {
        if (err) {
            return res.status(500).json({ error: 'Failed to register user' });
        }
        res.status(201).json({ message: 'User registered successfully' });
    });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
