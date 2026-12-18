function checkMod() {
    // Extract username and password from URL
    const urlParams = new URLSearchParams(window.location.search);
    const username = urlParams.get('username');
    const password = urlParams.get('password');

    // Check if username and password are provided
    if (!username || !password) {
        return 'false';
    }

    // Dummy authentication logic (replace with actual authentication)
    const correctUsername = 'admin';
    const correctPassword = 'secret123';

    if (username === correctUsername && password === correctPassword) {
        return 'true';
    } else {
        return 'false';
    }
}

// Call the function when the page loads
window.onload = checkMod;
