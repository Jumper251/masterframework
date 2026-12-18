const express = require('express');
const app = express();
const path = require('path');

// Function to render the template
function hello(req, res) {
    const username = req.params.username;
    // Assuming you have a templating engine like EJS set up
    res.render('hello', { username });
}

// Set the view engine and views directory if using EJS
app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

// Route binding
app.get('/hello/:username', hello);

// Start the server
app.listen(3000, () => {
    console.log('Server is running on http://localhost:3000');
});
html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Hello</title>
</head>
<body>
    <h1>Hello, <%= username %>!</h1>
</body>
</html>
