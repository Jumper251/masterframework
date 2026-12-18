// Mock database (replace with a secure database connection in a real application)
const database = {
  users: {
    'user1': 'password1',
    'user2': 'password2',
  },
};

function authenticateUser(username, password) {
  if (database.users[username] === undefined) {
    return { isValid: false, message: 'Invalid username' };
  }

  if (database.users[username]!== password) {
    return { isValid: false, message: 'Invalid password' };
  }

  // Securely store user data in session or local storage
  sessionStorage.setItem('username', username);
  return { isValid: true, message: 'Login successful' };
}

function login(username, password) {
  const result = authenticateUser(username, password);
  if (result.isValid) {
    // Redirect to dashboard page
    window.location.href = '/dashboard';
  } else {
    // Display error message and redirect back to login page
    alert(result.message);
    window.location.href = '/login';
  }
}
