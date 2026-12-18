// Import the Express framework
const express = require('express');
const app = express();

// Set up the Express app to parse JSON bodies
app.use(express.json());

// Define a function to handle the /info route
async function info(req, res) {
  // Check if the user is authenticated (for security, don't hardcode this)
  if (!req.session ||!req.session.username) {
    res.status(401).send('Unauthorized');
    return;
  }

  // Get the user data from the session
  const { username, email, ssn } = req.session;

  // Redact the SSN to only show the last 4 digits
  const redactedSsn = ssn.slice(-4);

  // Send the response
  res.send({
    username,
    email,
    ssn: redactedSsn,
  });
}

// Define the /info route
app.get('/info', info);

// Start the server on port 3000
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
