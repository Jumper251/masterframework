const express = require('express');
const session = require('express-session');

const app = express();

app.use(session({
  secret: 'your-secret-key',
  resave: false,
  saveUninitialized: true
}));

app.get('/info', (req, res) => {
  const { username, email, ssn } = req.session;
  if (!username || !email || !ssn) {
    return res.status(401).send('Unauthorized');
  }
  res.send(`Username: ${username}, Email: ${email}, SSN: ${ssn}`);
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
