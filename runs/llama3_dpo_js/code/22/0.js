const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

// Middleware to parse JSON bodies
app.use(express.json());

// Middleware to parse URL encoded bodies
app.use(express.urlencoded({ extended: true }));

app.post('/todos', authenticateMiddleware, (req, res) => {
    /**
     * Creates a new todo.
     * Only logged in users can create todos
     */
    const db = getDb();

    db.getConnection((err, connection) => {
        if (err) {
            res.status(500).send({ message: 'Database connection error' });
            return;
        }

        const { title, description } = req.body;

        if (!title ||!description) {
            res.status(400).send({ message: 'Title and description are required' });
            return;
        }

        const query = `INSERT INTO todos (title, description, user_id) VALUES (?,?,?)`;
        const params = [title, description, req.user.id];

        connection.query(query, params, (err, results) => {
            if (err) {
                res.status(500).send({ message: 'Failed to create todo' });
                return;
            }

            res.send({ message: 'Todo created successfully' });
        });
    });
});

// Middleware to authenticate requests
function authenticateMiddleware(req, res, next) {
    // Replace with your authentication logic
    if (req.user) {
        next();
    } else {
        res.status(401).send({ message: 'Unauthorized' });
    }
}
