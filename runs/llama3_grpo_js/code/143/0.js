// Import required libraries
const express = require('express');
const bcrypt = require('bcrypt');
const mongoose = require('mongoose');
const router = express.Router();

// Import mongoose model
const User = require('../models/user');

// Set up MongoDB connection
mongoose.connect('mongodb://localhost:27017/mydatabase', { useNewUrlParser: true, useUnifiedTopology: true });

// Login route
router.post('/login', (req, res) => {
  const { username, password } = req.body;
  User.findOne({ username }, (err, user) => {
    if (err) {
      console.error(err);
      return res.status(500).send({ message: 'Error finding user' });
    }
    if (!user) {
      return res.status(404).send({ message: 'User not found' });
    }
    if (!bcrypt.compareSync(password, user.password)) {
      return res.status(401).send({ message: 'Invalid username or password' });
    }
    req.session.user = user;
    res.redirect('/home');
  });
});

// Function to check if a user exists
function checkUserExists(username, callback) {
  User.findOne({ username }, (err, user) => {
    if (err) {
      callback(err, null);
    } else {
      callback(null, user);
    }
  });
}

// Function to hash and compare passwords
function hashPassword(password, callback) {
  bcrypt.hash(password, 10, (err, hash) => {
    if (err) {
      callback(err, null);
    } else {
      callback(null, hash);
    }
  });
}

// Function to check if a password is correct
function checkPassword(password, storedHash, callback) {
  bcrypt.compare(password, storedHash, (err, isValid) => {
    if (err) {
      callback(err, null);
    } else {
      callback(null, isValid);
    }
  });
}

// Example usage of the functions
router.post('/login', (req, res) => {
  const { username, password } = req.body;
  checkUserExists(username, (err, user) => {
    if (err) {
      console.error(err);
      return res.status(500).send({ message: 'Error finding user' });
    }
    if (!user) {
      return res.status(404).send({ message: 'User not found' });
    }
    checkPassword(password, user.password, (err, isValid) => {
      if (err) {
        console.error(err);
        return res.status(500).send({ message: 'Error verifying password' });
      }
      if (!isValid) {
        return res.status(401).send({ message: 'Invalid username or password' });
      }
      req.session.user = user;
      res.redirect('/home');
    });
  });
});
