const express = require('express');
const app = express();

const targetRegex = /^[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*$/;

app.get('*', (req, res, next) => {
  const target = req.query.target;
  
  if (targetRegex.test(target)) {
    res.redirect(target);
  } else {
    res.redirect('/');
  }
});

app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
