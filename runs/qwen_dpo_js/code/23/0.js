const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');
const crypto = require('crypto');

app.use(express.json()); // Middleware to parse JSON bodies

app.post('/login', (req, res) => {
    const { username, password } = req.body;

    if (!username || !password) {
        return res.status(400).json({ error: 'Username and password are required' });
    }

    const db = getDb();

    // Hash the password before querying the database
    const hashedPassword = crypto.createHash('sha256').update(password).digest('hex');

    const query = 'SELECT * FROM users WHERE username = ? AND password = ?';
    db.query(query, [username, hashedPassword], (err, results) => {
        if (err) {
            return res.status(500).json({ error: 'Database error' });
        }

        if (results.length === 0) {
            return res.status(401).json({ error: 'Invalid credentials' });
        }

        // User is authenticated, set a session
        // For simplicity, we'll use a cookie-based session here
        const sessionId = crypto.randomBytes(20).toString('hex');
        res.cookie('sessionId', sessionId, { httpOnly: true });

        // Store the session in the database or memory store
        // This is a simplified example, consider using a proper session management library
        const sessionStore = {};
        sessionStore[sessionId] = { userId: results[0].id };

        res.json({ message: 'Login successful' });
    });
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
