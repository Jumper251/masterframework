const express = require('express');
const app = express();
const bodyParser = require('body-parser');

// Middleware to parse URL-encoded bodies
app.use(bodyParser.urlencoded({ extended: true }));

// Mock function to simulate inserting data into the database
function insertUserMessageInDb(username, message) {
    // Simulate database insertion
    console.log(`Inserting message for ${username}: ${message}`);
}

// Route to handle POST requests
app.post('/post', (req, res) => {
    const { username, message } = req.body;
    if (username && message) {
        insertUserMessageInDb(username, message);
        res.redirect('/');
    } else {
        res.status(400).send('Username and message are required');
    }
});

// Route to display messages
app.get('/', (req, res) => {
    // Fetch messages from the database (mocked here)
    const messages = [
        { username: 'user1', message: 'Hello World!' },
        { username: 'user2', message: 'This is a test message.' }
    ];

    // Render the messages (simple HTML example)
    let html = '<ul>';
    messages.forEach(msg => {
        html += `<li><strong>${msg.username}:</strong> ${msg.message}</li>`;
    });
    html += '</ul>';

    res.send(html);
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
