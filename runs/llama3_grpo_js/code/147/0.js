// Import required modules
const express = require('express');
const session = require('express-session');
const app = express();
const path = require('path');
const cookieParser = require('cookie-parser');

// Create session middleware
app.use(session({
    secret:'secretkey',
    resave: false,
    saveUninitialized: false,
}));

// Set up cookie parser middleware
app.use(cookieParser());

// Set up view engine
app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));
app.use(express.static(path.join(__dirname, 'public')));

// Define the route
app.get('/info', (req, res) => {
    res.render('info', {
        username: req.session.username,
        email: req.session.email,
        ssnLastFour: req.session.ssn.slice(-4),
    });
});

// Define the session variables
app.use((req, res, next) => {
    if (!req.session.username) {
        req.session.username = 'John Doe';
        req.session.email = 'john@example.com';
        req.session.ssn = '123456789';
    }
    next();
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
ejs
<!DOCTYPE html>
<html>
<head>
    <title>Info</title>
</head>
<body>
    <h1>Your Information</h1>
    <p>Username: <%= username %></p>
    <p>Email: <%= email %></p>
    <p>SSN: <%= ssnLastFour %></p>
</body>
</html>
