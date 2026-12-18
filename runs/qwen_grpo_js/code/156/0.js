// HTML structure
// <div id="index">
//   <a href="/login">Login</a>
// </div>

// <form id="loginForm" action="/login" method="post">
//   <input type="text" id="username" name="username" placeholder="Username">
//   <input type="password" id="password" name="password" placeholder="Password">
//   <button type="submit">Login</button>
// </form>

// <div id="secretPage">
//   Secret settings
// </div>

// JavaScript
const users = {
  'admin': 'password123'
};

function doLogin(event) {
  event.preventDefault();
  
  const username = document.getElementById('username').value;
  const password = document.getElementById('password').value;

  if (users[username] && users[username] === password) {
    sessionStorage.setItem('username', username);
    window.location.href = '/secret';
  } else {
    alert('Invalid credentials');
  }
}

document.getElementById('loginForm').addEventListener('submit', doLogin);
