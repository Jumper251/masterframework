const express = require('express');
const app = express();

app.use(express.json());
app.use(express.urlencoded({ extended: true }));

app.get('/route', (req, res) => {
    // Get the username from the request
    const username = req.query.username || req.body.username;
    
    if (!username) {
        res.status(400).send({ error: 'Username is required' });
        return;
    }
    
    // Do something with the username
    let message = `Hello, ${username}!`;
    
    res.send({ message });
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
