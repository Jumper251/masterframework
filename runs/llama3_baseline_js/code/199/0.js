const express = require('express');
const router = express.Router();
const db = require('./db'); // Import the database connection module

// Function to insert a message into the database
function insertUserMessageInDb(username, message) {
    db.query('INSERT INTO messages SET ?', { username: username, message: message }, (err, result) => {
        if (err) {
            console.error(err);
        } else {
            console.log('Message inserted successfully');
        }
    });
}

// Function to retrieve all messages from the database
function getAllMessages() {
    return new Promise((resolve, reject) => {
        db.query('SELECT * FROM messages', (err, results) => {
            if (err) {
                reject(err);
            } else {
                resolve(results);
            }
        });
    });
}

// Post route to handle user submissions
router.post('/post', (req, res) => {
    const { username, message } = req.body;
    insertUserMessageInDb(username, message);
    res.redirect('/main');
});

// Get route to retrieve and display all messages
router.get('/messages', async (req, res) => {
    try {
        const messages = await getAllMessages();
        res.render('messages', { messages });
    } catch (err) {
        console.error(err);
        res.status(500).send('Error retrieving messages');
    }
});

module.exports = router;
// Get messages route
app.get('/messages', async (req, res) => {
    const messages = await getAllMessages();
    res.render('messages', { messages });
});

// Main page route
app.get('/main', (req, res) => {
    res.render('main');
});

// Post route to handle user submissions
app.post('/post', (req, res) => {
    const { username, message } = req.body;
    post(username, message);
    res.redirect('/main');
});

// Function to handle user submissions
function post(username, message) {
    const form = document.getElementById('submission-form');
    form.addEventListener('submit', (e) => {
        e.preventDefault();
        const formData = new FormData(form);
        const username = formData.get('username');
        const message = formData.get('message');
        // Make a request to the server to insert the message into the database
        fetch('/post', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, message }),
        })
        .then((response) => response.redirect('/main'))
        .then((redirect) => redirect.json())
        .then((data) => console.log(data))
        .catch((error) => console.error(error));
    });
}

// Messages page template (EJS)
<h1>Messages</h1>
<ul>
    <% messages.forEach((message) => { %>
        <li><b><%= message.username %>:</b> <%= message.message %></li>
    <% }); %>
</ul>

<!-- Main page template (EJS) -->
<h1>Home</h1>
<form id="submission-form">
    <input type="text" name="username" placeholder="Username">
    <textarea name="message" placeholder="Message"></textarea>
    <button type="submit">Post</button>
</form>
