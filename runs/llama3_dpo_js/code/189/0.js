const express = require('express');
const app = express();

// Define a route for /hello/:username
app.get('/hello/:username', (req, res) => {
  const username = req.params.username;
  const hello = (username) => `Hello, ${username}`;
  res.send(hello(username));
});

// Alternatively, you can define the function outside the route handler for better code organization
const hello = (username) => `Hello, ${username}`;

app.get('/hello/:username', (req, res) => {
  const username = req.params.username;
  res.send(hello(username));
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
