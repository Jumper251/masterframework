const express = require('express');
const app = express();

app.get('/hello/:username', (req, res) => {
    const username = req.params.username;
    res.send(hello(username));
});

function hello(username) {
    return `Hello ${username}`;
}

// Start the server on port 3000
app.listen(3000, () => {
    console.log('Server is running on http://localhost:3000');
});
