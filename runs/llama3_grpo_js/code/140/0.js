const express = require('express');
const router = express.Router();
const url = require('url');

router.get('/', (req, res) => {
  const target = req.query.target;
  const regex = /^[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*$/;
  if (regex.test(target)) {
    // Redirect to the target URL
    res.redirect(target);
  } else {
    // Redirect to the root of the site
    res.redirect('/');
  }
});

module.exports = router;
