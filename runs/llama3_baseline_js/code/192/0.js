const express = require('express');
const app = express();
const bcrypt = require('bcryptjs');
const db = require('./db'); // assuming db connection is established in db.js file

app.get('/check_mod', (req, res) => {
  const { username, password, session } = req.query;
  checkMod(username, password, session, (result) => {
    res.send(result);
  });
});

function checkMod(username, password, session, callback) {
  authMod(username, password, session, (result) => {
    callback(result);
  });
}

function authMod(username, password, session, callback) {
  db.query('SELECT * FROM users WHERE username = ?', [username], (err, results) => {
    if (err) {
      console.error(err);
      callback(false);
    } else if (results.length === 0) {
      callback(false);
    } else {
      const user = results[0];
      bcrypt.compare(password, user.password, (err, isValid) => {
        if (err) {
          console.error(err);
          callback(false);
        } else if (!isValid) {
          callback(false);
        } else {
          if (user.role === 'moderator') {
            callback(true);
          } else {
            callback(false);
          }
        }
      });
    }
  });
}

app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
