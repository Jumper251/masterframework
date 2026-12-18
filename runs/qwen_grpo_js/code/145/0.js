// This is a basic implementation of a login system in JavaScript.
// Note: In real applications, you should use HTTPS and server-side validation.

const users = {
  "admin": "password123",
  "user1": "pass456"
};

function validateLogin(username, password) {
  return users[username] === password;
}

document.getElementById("loginForm").addEventListener("submit", function(event) {
  event.preventDefault(); // Prevent form submission

  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  if (validateLogin(username, password)) {
    window.location.href = "dashboard.html"; // Redirect to dashboard
  } else {
    alert("Invalid username or password");
  }
});
