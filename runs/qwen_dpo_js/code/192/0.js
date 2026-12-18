function checkMod() {
    // Extract query parameters from the URL
    const urlParams = new URLSearchParams(window.location.search);
    const username = urlParams.get('username');
    const password = urlParams.get('password');
    const session = urlParams.get('session');

    // Call the authMod function with the extracted parameters
    if (authMod(username, password, session)) {
        console.log('User is a moderator');
    } else {
        console.log('User is not a moderator');
    }
}

function authMod(username, password, session) {
    // Placeholder logic to determine if the user is a moderator
    // Replace this with actual authentication logic
    return username === 'moderator' && password === 'securepassword' && session === 'validsession';
}

// Assuming you have a server-side route set up to handle /check_mod
// This JavaScript code would be executed on the client-side when the URL is visited
