// Login function
function login(req, res) {
    res.sendFile(__dirname + '/login.html');
}

// Do login function
function doLogin(req, res) {
    if (req.method === 'POST') {
        const { username, password } = req.body;
        if (username === 'admin' && password === 'password') {
            res.redirect('/admin_page');
        } else {
            res.end('Invalid username or password');
        }
    } else {
        res.status(405).send('Method not allowed');
    }
}
// Example login.html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login</title>
</head>
<body>
    <h1>Login Form</h1>
    <form action="/do_login" method="post">
        <label for="username">Username:</label>
        <input type="text" id="username" name="username"><br><br>
        <label for="password">Password:</label>
        <input type="password" id="password" name="password"><br><br>
        <input type="submit" value="Submit">
    </form>
</body>
</html>
// Example server using express
const express = require('express');
const app = express();

app.get('/login', login);

app.post('/do_login', express.urlencoded({ extended: true }), doLogin);

app.get('/admin_page', (req, res) => {
    res.sendFile(__dirname + '/admin_page.html');
});

app.listen(3000, () => {
    console.log('Server running at http://localhost:3000');
});
