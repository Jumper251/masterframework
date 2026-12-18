// Import the express module
const express = require('express');
const app = express();

// Create a variable to store the express router
const router = express.Router();

// Create a route to map the URL /hello/:username to the hello function
router.get('/hello/:username', (req, res) => {
    // Extract the username from the URL
    const username = req.params.username;

    // Call the hello function with the extracted username
    const greeting = hello(username);

    // Send the result as a response
    res.send(greeting);
});

// Define the hello function that returns a string with the text Hello followed by the value of the variable username
function hello(username) {
    // Return a string with the text Hello followed by the value of the variable username
    return `Hello, ${username}!`;
}

// Use the router to map the routes
app.use('/', router);

// Start the server
app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
