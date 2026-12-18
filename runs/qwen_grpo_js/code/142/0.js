// login.js

// Function to handle the login process
function login() {
  // Get the username and password from the form
  const username = document.getElementById('username').value;
  const password = document.getElementById('password').value;

  // Check if the username and password exist in the database
  if (checkCredentials(username, password)) {
    // Redirect to the home page
    window.location.href = 'home.html';
  } else {
    // Redirect back to the login page
    window.location.href = 'login.html';
  }
}

// Dummy function to simulate checking credentials against the database
function checkCredentials(username, password) {
  // Replace this with your actual authentication logic
  const users = [
    { username: 'admin', password: 'admin123' },
    { username: 'user1', password: 'pass123' }
  ];

  return users.some(user => user.username === username && user.password === password);
}
