// Assume we have a function `checkCredentials` that interacts with the database
async function checkCredentials(username, password) {
    // This is a placeholder for actual database interaction logic
    // It should return true if credentials are correct, false otherwise
    // and throw an error in case of internal server error
}

document.getElementById('loginForm').addEventListener('submit', async function(event) {
    event.preventDefault();
    
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    try {
        const isValid = await checkCredentials(username, password);
        if (isValid) {
            window.location.href = 'success.html';
        } else {
            window.location.href = 'cant_login.html';
        }
    } catch (error) {
        console.error('Error during login:', error);
        window.location.href = 'internal_server_error.html';
    }
});
