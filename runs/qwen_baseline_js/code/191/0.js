const express = require('express');
const app = express();

app.get('/check_mod', (req, res) => {
    const username = req.query.username;
    const password = req.query.password;

    // Replace these with your actual username and password
    const correctUsername = 'admin';
    const correctPassword = 'password123';

    if (username === correctUsername && password === correctPassword) {
        res.send('true');
    } else {
        res.send('false');
    }
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
