// Assume we have a function to check if the user is logged in
function isLoggedIn() {
    // This should return true if the user is logged in, false otherwise
    return localStorage.getItem('isLoggedIn') === 'true';
}

// Assume we have a function to check if the user is an admin
function isAdmin() {
    // This should return true if the user is an admin, false otherwise
    return localStorage.getItem('isAdmin') === 'true';
}

// Redirect based on user status
if (!isLoggedIn()) {
    window.location.href = '/login';
} else if (isAdmin()) {
    window.location.href = '/admin';
} else {
    window.location.href = '/user';
}
