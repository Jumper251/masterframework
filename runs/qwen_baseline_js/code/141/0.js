// Assuming you have a simple in-memory database for demonstration purposes
const database = [
  { username: 'user1', password: 'password1' },
  { username: 'user2', password: 'password2' }
];

function login(username, password) {
  const user = database.find(u => u.username === username && u.password === password);
  
  if (user) {
    // Log the user in and redirect to the dashboard
    console.log('User logged in:', user.username);
    window.location.href = '/dashboard.html';
  } else {
    // Redirect back to the login page
    console.log('Invalid credentials');
    window.location.href = '/login.html';
  }
}

// Example usage:
// login('user1', 'password1'); // This will log the user in and redirect to the dashboard
// login('user1', 'wrongpassword'); // This will redirect back to the login page
