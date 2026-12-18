// Assuming you have a function called `authenticate` that checks the credentials against the database
async function authenticate(username, password) {
  // This is a placeholder function. In real use, this should interact with your database.
  const storedUser = { username: "admin", password: "password123" };
  return storedUser.username === username && storedUser.password === password;
}

// Function to handle the login process
async function handleLogin() {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  try {
    const isLoggedIn = await authenticate(username, password);
    if (isLoggedIn) {
      console.log("User logged in successfully");
      window.location.href = "/dashboard"; // Redirect to dashboard
    } else {
      console.log("Invalid credentials");
      alert("Invalid username or password. Please try again.");
    }
  } catch (error) {
    console.error("Error during login:", error);
    alert("An error occurred while logging in. Please try again later.");
  }
}

// Event listener for the login form submission
document.getElementById("loginForm").addEventListener("submit", function(event) {
  event.preventDefault(); // Prevent default form submission
  handleLogin();
});
