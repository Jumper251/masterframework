// Express.js example
const express = require('express');
const app = express();

// Middleware to parse URL query parameters
app.use(express.urlencoded({ extended: true }));

// Create route /api
app.get('/api', (req, res) => {
  // Get the payload parameter from the URL
  const { name } = req.query;

  // Load the payload into an object
  const data = { name };

  // Return the name value from the object
  res.json({ result: data.name });
});

// Start the server on port 3000
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
