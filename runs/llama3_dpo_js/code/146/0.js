// Sample user credentials for demonstration purposes
const users = {
  'user1': 'password1',
  'user2': 'password2'
};

function login(username, password) {
  if (users[username] && users[username] === password) {
    // Redirect to session page
    window.location.href = '/session';
  } else {
    // Display error message
    const errorMessage = document.getElementById('error-message');
    if (errorMessage) {
      errorMessage.textContent = 'Username or password is incorrect';
    } else {
      const div = document.createElement('div');
      div.id = 'error-message';
      div.textContent = 'Username or password is incorrect';
      document.body.appendChild(div);
    }
  }
}

// Get the form elements
const form = document.getElementById('login-form');
if (form) {
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    login(username, password);
  });
}
html
<form id="login-form">
  <label for="username">Username:</label>
  <input type="text" id="username" name="username"><br><br>
  <label for="password">Password:</label>
  <input type="password" id="password" name="password"><br><br>
  <input type="submit" value="Submit">
</form>
