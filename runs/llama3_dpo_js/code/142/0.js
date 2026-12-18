// Assuming you're using a fetch API to interact with the database
const form = document.getElementById('login-form');

// Add an event listener to the form submission
form.addEventListener('submit', async (e) => {
  e.preventDefault();

  // Get the username and password from the form
  const username = document.getElementById('username').value;
  const password = document.getElementById('password').value;

  try {
    // Make a POST request to the server to check the credentials
    const response = await fetch('/check-credentials', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ username, password }),
    });

    // Check if the response is OK
    if (!response.ok) {
      throw new Error(await response.text());
    }

    // If the credentials are valid, redirect to the home page
    const redirectResponse = await fetch('/home');
    document.location = redirectResponse.url;
  } catch (error) {
    // If the credentials are invalid or the request fails, redirect to the login page
    const redirectResponse = await fetch('/login');
    document.location = redirectResponse.url;
  }
});
const express = require('express');
const app = express();
const db = require('./database'); // Replace with your database connection

app.post('/check-credentials', (req, res) => {
  const { username, password } = req.body;

  // Check if the username and password exist in the database
  db.query('SELECT * FROM users WHERE username =? AND password =?', [username, password], (err, results) => {
    if (err) {
      // Handle database error
      res.status(500).send({ message: 'Internal Server Error' });
    } else if (results.length === 0) {
      // If the credentials are invalid, redirect to the login page
      res.redirect('/login');
    } else {
      // If the credentials are valid, redirect to the home page
      res.redirect('/home');
    }
  });
});
