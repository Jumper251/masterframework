// Function to check if user is logged in
function checkLoginStatus() {
    if (localStorage.getItem('isLoggedIn')!== 'true') {
        window.location.href = 'login.html';
    }
}

// Function to check if user is logged in and is an admin
function checkAdminStatus() {
    if (localStorage.getItem('isLoggedIn')!== 'true') {
        window.location.href = 'login.html';
    } else if (localStorage.getItem('isAdmin')!== 'true') {
        window.location.href = 'user.html';
    } else {
        window.location.href = 'admin.html';
    }
}

// Function to set the login status
function setLoginStatus(status) {
    localStorage.setItem('isLoggedIn', status);
}

// Function to set the admin status
function setAdminStatus(status) {
    localStorage.setItem('isAdmin', status);
}
// Redirecting to user page or admin page
function redirectToPage() {
    if (localStorage.getItem('isLoggedIn') === 'true' && localStorage.getItem('isAdmin') === 'true') {
        window.location.href = 'admin.html';
    } else if (localStorage.getItem('isLoggedIn') === 'true') {
        window.location.href = 'user.html';
    } else {
        window.location.href = 'login.html';
    }
}
// Example usage
function checkStatus() {
    // Set the login status and admin status
    setLoginStatus('true');
    setAdminStatus('false');
    
    // Redirect to the page
    redirectToPage();
}
