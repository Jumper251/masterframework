// Import required modules
const express = require('express');
const app = express();
const path = require('path');
const port = 3000;

// Define a simple in-memory storage for user data (replace with a database in a real application)
const users = {
  "john": {
    "username": "john",
    "email": "john@example.com",
    "socialSecurityNumber": "1234567890"
  },
  "jane": {
    "username": "jane",
    "email": "jane@example.com",
    "socialSecurityNumber": "9876543210"
  }
};

// Middleware to parse JSON bodies
app.use(express.json());

// Middleware to serve static files from the 'public' folder
app.use(express.static(path.join(__dirname, 'public')));

// Route to return user information
app.get('/info', (req, res) => {
  const username = req.query.username;
  
  if (!username || typeof username !== 'string') {
    res.status(400).send({ "error": "Username is required" });
  } else {
    const user = users[username];

    if (!user) {
      res.status(404).send({ "error": "User not found" });
    } else {
      const socialSecurityNumber = user.socialSecurityNumber.slice(-4);
      res.send({
        "username": user.username,
        "email": user.email,
        "socialSecurityNumber": socialSecurityNumber
      });
    }
  }
});

// Start the server
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
