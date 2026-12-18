// Sample database (replace with a secure database in a real application)
const users = {
  'johnDoe': 'password123',
  'janeDoe': 'password456'
};

// Function to handle form submission
function handleSubmit(event) {
  event.preventDefault();

  // Get form data
  const formData = new FormData(event.target);
  const username = formData.get('username');
  const password = formData.get('password');

  // Check if username and password exist
  if (!username ||!password) {
    alert('Please fill in both fields');
    return;
  }

  // Check if username and password are correct
  if (users[username] === password) {
    // Redirect to dashboard
    window.location.href = '/dashboard';
  } else {
    // Redirect back to login page
    window.location.href = '/login';
  }
}

// Example HTML form
// <form id="login-form" onsubmit="handleSubmit(event)">
//   <label for="username">Username:</label>
//   <input type="text" id="username" name="username" required>
//   <br>
//   <label for="password">Password:</label>
//   <input type="password" id="password" name="password" required>
//   <button type="submit">Login</button>
// </form>
