// Sample in-memory database
const users = [
  { username: 'john', password: 'hello' },
  { username: 'jane', password: 'world' },
];

// Function to check login credentials
function checkLogin(username, password) {
  const user = users.find((user) => user.username === username);
  if (user && user.password === password) {
    return user;
  }
  return null;
}

// Login function
function login(username, password) {
  const user = checkLogin(username, password);
  if (user) {
    console.log(`Login successful for user: ${username}`);
    // Redirect to dashboard
    window.location.href = '/dashboard';
  } else {
    console.log(`Login failed for user: ${username}`);
    // Redirect back to login page
    window.location.href = '/login';
  }
}

// Example usage:
document.getElementById('login-form').addEventListener('submit', (e) => {
  e.preventDefault();
  const username = document.getElementById('username').value;
  const password = document.getElementById('password').value;
  login(username, password);
});
// script.js
// Add event listener to dashboard page to log out user
document.getElementById('logout-btn').addEventListener('click', () => {
  window.location.href = '/login';
});
// Add event listener to login page to log out user
document.getElementById('logout-btn').addEventListener('click', () => {
  window.location.href = '/login';
});
