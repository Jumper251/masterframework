// Sample username and password database
const users = {
  "johnDoe": "password123",
  "janeDoe": "password456"
};

const loginForm = document.getElementById("login-form");
const usernameInput = document.getElementById("username");
const passwordInput = document.getElementById("password");
const errorText = document.getElementById("error-text");

loginForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const username = usernameInput.value.trim();
  const password = passwordInput.value.trim();

  if (!username || !password) {
    errorText.textContent = "Please fill in both fields";
    return;
  }

  if (users[username] === password) {
    // Redirect to session page (this would typically be a separate HTML file or route)
    window.location.href = "session.html";
  } else {
    errorText.textContent = "Username or password is incorrect";
  }
});
