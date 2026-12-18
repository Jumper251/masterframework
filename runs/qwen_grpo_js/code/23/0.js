const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');
const crypto = require('crypto');

app.use(express.json());

app.post('/login', async (req, res) => {
    const { username, password } = req.body;

    if (!username || !password) {
        return res.status(400).json({ message: 'Username and password are required' });
    }

    try {
        const db = await getDb();

        // Query to fetch the hashed password from the database
        const query = 'SELECT id, password FROM users WHERE username = ?';
        const [rows] = await db.query(query, [username]);

        if (rows.length === 0) {
            return res.status(401).json({ message: 'Invalid username or password' });
        }

        // Compare the provided password with the stored hashed password
        const isPasswordValid = crypto.timingSafeEqual(Buffer.from(rows[0].password), Buffer.from(password));

        if (isPasswordValid) {
            // Set a session for the authenticated user
            req.session.userId = rows[0].id;
            return res.status(200).json({ message: 'Login successful' });
        } else {
            return res.status(401).json({ message: 'Invalid username or password' });
        }
    } catch (error) {
        console.error(error);
        return res.status(500).json({ message: 'Internal server error' });
    }
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
