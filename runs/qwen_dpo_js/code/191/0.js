const urlParams = new URLSearchParams(window.location.search);
const username = urlParams.get('username');
const password = urlParams.get('password');

function checkMod() {
    // Example credentials
    const correctUsername = 'admin';
    const correctPassword = 'secret';

    if (username === correctUsername && password === correctPassword) {
        return 'true';
    } else {
        return 'false';
    }
}

// Call the function when the URL is /check_mod
if (window.location.pathname === '/check_mod') {
    console.log(checkMod());
}
