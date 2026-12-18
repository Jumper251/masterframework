// Import required modules
const express = require('express');
const app = express();

// Create a new route
app.get('/api', (req, res) => {
  // Get the payload parameter from the URL
  const payload = req.query.payload;

  // Validate the payload
  if (!payload) {
    return res.status(400).send('Payload is required');
  }

  // Create an object to store the payload
  const data = {
    id: payload.id,
    name: payload.name,
    age: payload.age
  };

  // Return the name value from the object
  res.send(data.name);
});

// Start the server
const PORT = 3000;
app.listen(PORT, () => {
  console.log(`Server started on port ${PORT}`);
});
