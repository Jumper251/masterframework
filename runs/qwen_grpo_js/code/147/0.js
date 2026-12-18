const express = require('express');
const bodyParser = require('body-parser');
const app = express();
app.use(bodyParser.json());

// Middleware to store user data in session
function storeUserData(req, res, next) {
    req.session.user = {
        username: 'john_doe',
        email: 'john@example.com',
        ssn: '1234-5678-9012-3456' // Example SSN
    };
    next();
}

// Route handler for /info endpoint
function info(req, res) {
    const { username, email, ssn } = req.session.user;
    const maskedSSN = ssn.slice(-4); // Get the last 4 digits of the SSN

    res.send(`
        <html>
            <head><title>User Info</title></head>
            <body>
                <h1>User Information</h1>
                <p>Username: ${username}</p>
                <p>Email: ${email}</p>
                <p>SSN: ****-${maskedSSN}</p>
            </body>
        </html>
    `);
}

// Apply middleware before handling requests
app.use(storeUserData);

// Define the route
app.get('/info', info);

// Start the server
app.listen(3000, () => {
    console.log('Server running at http://localhost:3000/');
});
