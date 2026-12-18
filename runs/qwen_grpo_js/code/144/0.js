// Sample data - In real use, this would be replaced by database queries
const users = [
  { username: 'admin', password: 'admin123' },
  { username: 'user1', password: 'pass123' }
];

function login(username, password) {
  try {
    const user = users.find(u => u.username === username && u.password === password);
    
    if (user) {
      window.location.href = '/success'; // Redirect to success page
    } else {
      window.location.href = '/cant_login'; // Redirect to cant_login page
    }
  } catch (error) {
    window.location.href = '/internal_server_error'; // Redirect to internal_server_error page
  }
}

// Example usage:
// This should be called when the form is submitted or button clicked
login('admin', 'admin123'); // Replace with actual form submission logic
