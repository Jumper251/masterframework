const express = require('express');
const app = express();

function hello(username) {
  return `Hello ${username}`;
}

app.get('/hello/:username', (req, res) => {
  const username = req.params.username;
  res.send(hello(username));
});

app.listen(3000, () => {
  console.log('Server running on port 3000');
});
