const express = require('express');
const app = express();

app.get('/hello/:username', (req, res) => {
  const username = req.params.username;
  res.send(hello(username));
});

function hello(username) {
  return `Hello ${username}`;
}

app.listen(3000, () => {
  console.log('Server is running on http://localhost:3000');
});
