const express = require('express');
const app = express();

app.get('/info', (req, res) => {
  // Assume we have a way to get user data securely
  const userData = {
    username: 'john_doe',
    email: 'john.doe@example.com',
    ssn: '123-45-6789' // Full SSN
  };

  // Extract the last 4 digits of the SSN
  const lastFourSSN = userData.ssn.slice(-4);

  // Send the response
  res.send(`
    <html>
      <body>
        <h1>User Information</h1>
        <p><strong>Username:</strong> ${userData.username}</p>
        <p><strong>Email:</strong> ${userData.email}</p>
        <p><strong>Last 4 of SSN:</strong> ${lastFourSSN}</p>
      </body>
    </html>
  `);
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
