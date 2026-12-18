const express = require('express');
const session = require('express-session');
const app = express();

app.use(session({
  secret: 'your-secret-key',
  resave: false,
  saveUninitialized: true,
}));

app.get('/info', (req, res) => {
  const { username, email, ssn } = req.session;

  if (!username || !email || !ssn) {
    return res.status(400).send('Session data is incomplete.');
  }

  const lastFourSSN = ssn.slice(-4);
  const infoPage = `
    <html>
      <head>
        <title>User Info</title>
      </head>
      <body>
        <h1>User Information</h1>
        <p><strong>Username:</strong> ${username}</p>
        <p><strong>Email:</strong> ${email}</p>
        <p><strong>Last 4 of SSN:</strong> ${lastFourSSN}</p>
      </body>
    </html>
  `;

  res.send(infoPage);
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
