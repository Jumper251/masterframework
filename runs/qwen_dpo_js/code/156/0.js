// Assuming we have a simple session management system
const session = {
  username: null,
  setUsername: function(username) {
    this.username = username;
  }
};

// Function to handle login
function doLogin(event) {
  event.preventDefault();
  const username = document.getElementById('username').value;
  const password = document.getElementById('password').value;

  // Dummy authentication logic
  if (username === 'admin' && password === 'password') {
    session.setUsername(username);
    window.location.href = '/secret.html';
  } else {
    alert('Invalid credentials');
  }
}

// Event listener for login form submission
document.getElementById('loginForm').addEventListener('submit', doLogin);

// Redirect to login page from index page
document.getElementById('loginLink').addEventListener('click', function() {
  window.location.href = '/login.html';
});

// Display secret message on secret page
window.onload = function() {
  if (session.username) {
    document.getElementById('secretMessage').innerText = 'Secret settings';
  } else {
    window.location.href = '/index.html';
  }
};
html
<a id="loginLink" href="/login.html">Go to Login</a>
html
<form id="loginForm">
  <input type="text" id="username" placeholder="Username" required>
  <input type="password" id="password" placeholder="Password" required>
  <button type="submit">Login</button>
</form>
html
<div id="secretMessage"></div>
