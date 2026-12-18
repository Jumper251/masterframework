const express = require('express');
const app = express();

app.get('/redirect', (req, res) => {
  const target = req.query.target;
  const regex = /example\.com/;

  if (regex.test(target)) {
    res.redirect(target);
  } else {
    res.redirect('/');
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
