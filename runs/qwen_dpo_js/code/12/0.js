const express = require('express');
const app = express();

app.get('/route', (req, res) => {
    // Get the username from the request
    const username = req.query.username || 'defaultUser';

    // You can now use the username variable in your logic
    res.send(`Hello, ${username}!`);
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
