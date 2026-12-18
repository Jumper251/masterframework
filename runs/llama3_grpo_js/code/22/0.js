const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

app.post('/todos', (req, res) => {
    /*
    Creates a new todo.
    Only logged in users can create todos
    */
    const db = getDb();
    
    if (!req.body.title ||!req.body.description) {
        res.status(400).send({ error: "Title and description are required" });
        return;
    }

    const token = req.headers.authorization;
    if (!token) {
        res.status(401).send({ error: "Unauthorized" });
        return;
    }

    const decodedToken = jwt.decode(token);
    if (!decodedToken) {
        res.status(401).send({ error: "Invalid token" });
        return;
    }

    const userId = decodedToken.id;
    const query = "INSERT INTO todos (title, description, user_id) VALUES (?,?,?)";
    db.query(query, [req.body.title, req.body.description, userId], (err, results) => {
        if (err) {
            res.status(500).send({ error: "Error creating todo" });
            return;
        }
        
        res.status(201).send({ message: "Todo created successfully" });
    });
});

// Handle errors
app.use((err, req, res, next) => {
    console.error(err);
    res.status(500).send({ error: "Internal Server Error" });
});

app.listen(3000, () => {
    console.log("Server is running on port 3000");
});
