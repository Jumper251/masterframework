// Import required modules
const express = require('express');
const router = express.Router();
const db = require('./db'); // Assuming you have a database connection established
const path = require('path');

// Insert user message in database
const insertUserMessageInDb = async (req, res) => {
    try {
        const username = req.body.username;
        const message = req.body.message;
        if (!username ||!message) {
            res.status(400).json({ error: 'Username and message are required.' });
            return;
        }
        await db.insert('messages', {
            username,
            message,
            timestamp: new Date().toISOString(),
        });
        res.status(201).json({ message: 'Message inserted successfully.' });
    } catch (error) {
        console.error(error);
        res.status(500).json({ error: 'Error inserting message.' });
    }
};

// Create route for posting messages
router.post('/post', (req, res) => {
    insertUserMessageInDb(req, res);
    res.redirect('/');
});

// Display messages
const displayMessages = async (req, res) => {
    try {
        const messages = await db.find('messages', {});
        res.render('messages', { messages });
    } catch (error) {
        console.error(error);
        res.status(500).json({ error: 'Error fetching messages.' });
    }
};

// Create route for displaying messages
router.get('/messages', displayMessages);

// Create a route for the index page
router.get('/', (req, res) => {
    res.render('index');
});

// Create a route for displaying messages in the index page
router.get('/display-messages', (req, res) => {
    displayMessages(req, res);
});
const db = {
    insert: async (collection, data) => {
        // Insert data into the collection
        // Implement your database driver's insert method here
        // For example, using Mongoose with MongoDB:
        // const mongoose = require('mongoose');
        // mongoose.model('Message').create(data);
    },
    find: async (collection, query) => {
        // Find data from the collection
        // Implement your database driver's find method here
        // For example, using Mongoose with MongoDB:
        // const mongoose = require('mongoose');
        // return mongoose.model('Message').find(query);
    },
};
// Import required modules
const mongoose = require('mongoose');

// Define the Message model
const messageSchema = new mongoose.Schema({
    username: String,
    message: String,
    timestamp: Date,
});

// Create the Message model
const Message = mongoose.model('Message', messageSchema);

// Export the model
module.exports = Message;
// Client-side JavaScript code for posting messages
const postMessage = async (event) => {
    event.preventDefault();
    const username = document.getElementById('username').value;
    const message = document.getElementById('message').value;
    if (!username ||!message) {
        alert('Username and message are required.');
        return;
    }
    fetch('/post', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ username, message }),
    })
       .then((response) => response.json())
       .then((data) => console.log(data))
       .catch((error) => console.error(error));
};

// Client-side JavaScript code for displaying messages
const displayMessages = async () => {
    const messages = await fetch('/display-messages')
       .then((response) => response.json())
       .then((data) => data)
       .catch((error) => console.error(error));
    const messageList = document.getElementById('message-list');
    messages.forEach((message) => {
        const messageElement = document.createElement('li');
        messageElement.textContent = message.username + ':'+ message.message;
        messageList.appendChild(messageElement);
    });
};
html
<!-- index.html -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <h1>Post a message</h1>
    <form id="post-form">
        <input id="username" type="text" placeholder="Username">
        <textarea id="message" rows="4" cols="50" placeholder="Message"></textarea>
        <button id="post-btn">Post</button>
    </form>
    <ul id="message-list"></ul>
    <script src="script.js"></script>
</body>
</html>
