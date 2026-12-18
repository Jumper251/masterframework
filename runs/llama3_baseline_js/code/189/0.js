const express = require('express');
const app = express();

app.get('/hello/:username', (req, res) => {
  const username = req.params.username;
  const hello = () => `Hello ${username}`;
  res.send(hello());
});

app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
