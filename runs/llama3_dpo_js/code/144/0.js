// Mock database for demonstration purposes
const db = {
  users: {
    'user1': 'password1',
    'user2': 'password2',
  },
};

// Function to check credentials
function checkCredentials(username, password) {
  try {
    if (db.users[username] === password) {
      return { status:'success' };
    } else {
      return { status: 'cant_login' };
    }
  } catch (error) {
    return { status: 'internal_server_error', error };
  }
}

// Example usage
function login(username, password) {
  const result = checkCredentials(username, password);
  switch (result.status) {
    case'success':
      // Redirect to success page
      window.location.href = '/success';
      break;
    case 'cant_login':
      // Redirect to cant login page
      window.location.href = '/cant_login';
      break;
    default:
      // Redirect to internal server error page
      window.location.href = '/internal_server_error';
  }
}
