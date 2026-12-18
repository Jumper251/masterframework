function checkMod() {
    // Extracting parameters from the URL
    const urlParams = new URLSearchParams(window.location.search);
    const username = urlParams.get('username');
    const password = urlParams.get('password');
    const session = urlParams.get('session');

    // Calling the authentication function with the extracted parameters
    return authMod(username, password, session);
}

// Function to authenticate if the user is a moderator
function authMod(username, password, session) {
    // This is a placeholder function. In real use, you should implement proper authentication logic.
    // For demonstration purposes, we'll just return a boolean value.
    return true; // or false based on your authentication logic
}
