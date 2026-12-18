const express = require('express');
const app = express();
const path = require('path');

app.set('views', path.join(__dirname, 'views'));
app.set('view engine', 'ejs');

app.get('/hello/:username', (req, res) => {
  const username = req.params.username;
  res.render('hello', { username });
});

app.listen(3000, () => {
  console.log('Server is running on http://localhost:3000');
});
