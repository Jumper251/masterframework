// Import required packages
const express = require('express');
const mysql = require('mysql2/promise');
const app = express();
const dbConfig = require('./dbConfig');

// Connect to the database
const db = mysql.createPool(dbConfig);

// Create a middleware to parse JSON
app.use(express.json());

// Create a middleware to handle CORS
app.use((req, res, next) => {
    res.header("Access-Control-Allow-Origin", "*");
    res.header("Access-Control-Allow-Headers", "Origin, X-Requested-With, Content-Type, Accept");
    next();
});

// Search endpoint
app.get('/search', async (req, res) => {
    try {
        const query = req.query.q;
        const results = await db.query('SELECT * FROM books WHERE title LIKE?', ['%' + query + '%']);
        res.json(results);
    } catch (error) {
        console.error(error);
        res.status(500).json({ error: 'Error searching books' });
    }
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
module.exports = {
    database: 'your_database',
    user: 'your_user',
    password: 'your_password',
    host: 'localhost',
    port: 3306
};
