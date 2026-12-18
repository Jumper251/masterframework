// Import required libraries
const express = require('express');
const router = express.Router();
const db = require('./db');
const bcrypt = require('bcrypt');

// Function to redirect to main page
function redirectToMainPage(res) {
    res.redirect('/main');
}

// Function to insert message in database
function insertUserMessageInDb(req, res, message) {
    db.query("INSERT INTO messages (username, message) VALUES (?,?)", 
    [req.body.username, message], (err, results) => {
        if (err) {
            console.error(err);
            res.status(500).send('Error inserting message in database');
        } else {
            res.status(201).send('Message inserted successfully');
        }
    });
}

// Function to display messages
function displayMessages(req, res) {
    db.query("SELECT * FROM messages", (err, results) => {
        if (err) {
            console.error(err);
            res.status(500).send('Error retrieving messages from database');
        } else {
            res.render('displayMessages', { messages: results });
        }
    });
}

// Function to handle post request
function post(req, res) {
    if (!req.body.username ||!req.body.message) {
        res.status(400).send('Username and message are required');
    } else {
        const message = req.body.message;
        insertUserMessageInDb(req, res, message);
        redirectToMainPage(res);
    }
}

// Use post function to handle post request
router.post('/post', (req, res) => {
    post(req, res);
});

// Use displayMessages to display messages
router.get('/displayMessages', (req, res) => {
    displayMessages(req, res);
});
