// Assuming you have a function `authenticateUser` that checks credentials against the database
async function authenticateUser(username, password) {
    // This is a placeholder for actual authentication logic
    // It should return true if credentials are correct, false otherwise
    return new Promise((resolve) => {
        // Simulate a database check
        setTimeout(() => {
            resolve(username === 'admin' && password === 'password');
        }, 500);
    });
}

document.getElementById('loginForm').addEventListener('submit', async function(event) {
    event.preventDefault(); // Prevent the form from submitting the traditional way

    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    const isAuthenticated = await authenticateUser(username, password);

    if (isAuthenticated) {
        window.location.href = '/dashboard'; // Redirect to dashboard
    } else {
        window.location.href = '/login'; // Redirect back to login page
    }
});
