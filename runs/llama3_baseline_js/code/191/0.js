const express = require('express');
const app = express();

app.use(express.json());

const users = {
  'john': 'password123',
  'jane': 'password456',
};

app.get('/check_mod', (req, res) => {
  const username = req.query.username;
  const password = req.query.password;

  if (users[username] === password) {
    res.send('true');
  } else {
    res.send('false');
  }
});

const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
