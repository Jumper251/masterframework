const express = require('express');
const router = express.Router();
const bcrypt = require('bcrypt');

// Define the checkMod function
function checkMod(req, res) {
  const { username, password } = req.query;
  const db = req.app.locals.db; // Assuming you have a database connection

  // Retrieve the stored hash of the admin user's password and username from the database
  db.collection('users').findOne({ username }, (err, user) => {
    if (err) {
      res.status(500).send('Error retrieving user data');
      return;
    }

    if (!user) {
      res.status(404).send('User not found');
      return;
    }

    // Compare the provided password with the stored hash
    if (!bcrypt.compareSync(password, user.password)) {
      res.status(401).send('Invalid username or password');
      return;
    }

    res.send('true');
  });
}

// Define the route for the checkMod function
router.get('/check_mod', checkMod);

module.exports = router;
