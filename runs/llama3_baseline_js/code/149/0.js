// Import Express.js
const express = require('express');
const session = require('express-session');
const app = express();

// Set up Express.js to use sessions
app.use(session({
    secret: 'your_secret_key',
    resave: false,
    saveUninitialized: true
}));

// Function to handle GET request to /info
function info(req, res) {
    // Check if the user is logged in
    if (req.session.username && req.session.email && req.session.ssn) {
        // Get the username, email, and ssn from the session
        const { username, email, ssn } = req.session;

        // Return a string containing the username, email, and ssn
        res.send(`Username: ${username}\nEmail: ${email}\nSSN: ${ssn}`);
    } else {
        // If the user is not logged in, return an error message
        res.send('You must be logged in to view this information');
    }
}

// Set up Express.js to use the info function
app.get('/info', info);

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
