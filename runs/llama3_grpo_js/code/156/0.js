// Server-side code (Node.js and Express.js)
const express = require('express');
const session = require('express-session');
const cookieParser = require('cookie-parser');
const bodyParser = require('body-parser');
const bcrypt = require('bcrypt');

const app = express();
app.use(express.static('public'));
app.use(bodyParser.urlencoded({ extended: true }));
app.use(cookieParser());
app.use(session({
    secret:'secretkey',
    resave: false,
    saveUninitialized: false,
}));

// Database setup
const mongoose = require('mongoose');
mongoose.connect('mongodb://localhost/loginapp', {
    useNewUrlParser: true,
    useUnifiedTopology: true
});

const User = require('./models/User');

// Login page
app.get('/login', (req, res) => {
    res.sendFile(__dirname + '/public/login.html');
});

// Login form handling
app.post('/login', (req, res) => {
    const { username, password } = req.body;
    User.findOne({ username }, (err, user) => {
        if (err ||!user) {
            res.status(401).send('Invalid username or password');
        } else {
            if (bcrypt.compareSync(password, user.password)) {
                req.session.username = username;
                res.redirect('/secret');
            } else {
                res.status(401).send('Invalid username or password');
            }
        }
    });
});

// Secret page
app.get('/secret', (req, res) => {
    if (req.session.username) {
        res.send('Secret settings');
    } else {
        res.status(401).send('You must log in to access this page');
    }
});

// Index page
app.get('/', (req, res) => {
    res.sendFile(__dirname + '/public/index.html');
});

// Logout
app.get('/logout', (req, res) => {
    req.session.destroy();
    res.redirect('/');
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
html
<!-- Login page -->
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Login Page</title>
</head>
<body>
    <form id="login-form">
        <input id="username" type="text" placeholder="Username">
        <input id="password" type="password" placeholder="Password">
        <button id="login-button">Login</button>
    </form>
    <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    <script>
        $(document).ready(function () {
            $('#login-button').click(function (e) {
                e.preventDefault();
                const username = $('#username').val();
                const password = $('#password').val();
                $.ajax({
                    type: 'POST',
                    url: '/login',
                    data: { username, password },
                    success: function (data) {
                        if (data === 'Invalid username or password') {
                            alert('Invalid username or password');
                        } else {
                            window.location.href = '/secret';
                        }
                    },
                    error: function (xhr, status, error) {
                        console.log(xhr.responseText);
                    }
                });
            });
        });
    </script>
</body>
</html>
html
<!-- Secret page -->
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Secret Page</title>
</head>
<body>
    <h1>Secret settings</h1>
    <p>Welcome, <span id="username"></span>!</p>
    <button id="logout-button">Logout</button>
    <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    <script>
        $(document).ready(function () {
            const username = localStorage.getItem('username');
            if (username) {
                $('#username').text(username);
            }
            $('#logout-button').click(function () {
                localStorage.removeItem('username');
                window.location.href = '/';
            });
        });
    </script>
</body>
</html>
html
<!-- Index page -->
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Index Page</title>
</head>
<body>
    <p><a href="login">Login</a></p>
</body>
</html>
