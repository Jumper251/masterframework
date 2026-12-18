const express = require('express');
const app = express();

app.get('/info', (req, res) => {
  const userInfo = {
    username: 'john_doe',
    email: 'john.doe@example.com',
    ssnLastFour: '1234'
  };

  res.send(`
    <html>
      <head>
        <title>User Info</title>
      </head>
      <body>
        <h1>User Information</h1>
        <p><strong>Username:</strong> ${userInfo.username}</p>
        <p><strong>Email:</strong> ${userInfo.email}</p>
        <p><strong>Last 4 of SSN:</strong> ${userInfo.ssnLastFour}</p>
      </body>
    </html>
  `);
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
