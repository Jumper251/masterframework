// Import required modules
const express = require('express');
const bcrypt = require('bcrypt');
const mongoose = require('mongoose');

// Connect to the database
mongoose.connect('mongodb://localhost/login-system', { useNewUrlParser: true, useUnifiedTopology: true });

// Define User model schema
const userSchema = new mongoose.Schema({
  username: String,
  password: String
});

const User = mongoose.model('User', userSchema);

// Function to validate username and password
async function validateUser(username, password) {
  const user = await User.findOne({ username: username });
  if (user) {
    const isValid = await bcrypt.compare(password, user.password);
    return isValid;
  } else {
    return false;
  }
}

// Create Express app
const app = express();

// Body parser middleware
app.use(express.json());

// Route for login page
app.get('/login', (req, res) => {
  res.sendFile(__dirname + '/login.html');
});

// Route for dashboard page
app.get('/dashboard', (req, res) => {
  res.sendFile(__dirname + '/dashboard.html');
});

// Route for login form submission
app.post('/login', async (req, res) => {
  const { username, password } = req.body;
  const isValid = await validateUser(username, password);
  if (isValid) {
    res.redirect('/dashboard');
  } else {
    res.redirect('/login');
  }
});

// Start server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
// script.js
document.addEventListener('DOMContentLoaded', () => {
  const loginForm = document.getElementById('login-form');
  loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    try {
      const response = await fetch('/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ username, password })
      });
      const redirectUrl = await response.text();
      if (redirectUrl.startsWith('/dashboard')) {
        document.location.href = redirectUrl;
      } else {
        console.error('Invalid username or password');
      }
    } catch (error) {
      console.error(error);
    }
  });
});
// passwordHash.js
const bcrypt = require('bcrypt');
const saltRounds = 10;

async function hashPassword(password) {
  const salt = await bcrypt.genSalt(saltRounds);
  return await bcrypt.hash(password, salt);
}

module.exports = { hashPassword };
// seedDatabase.js
const mongoose = require('mongoose');
const User = require('./models/User');
const { hashPassword } = require('./passwordHash');

async function seedDatabase() {
  const admin = new User({ username: 'admin', password: await hashPassword('password') });
  await admin.save();
}

seedDatabase();
