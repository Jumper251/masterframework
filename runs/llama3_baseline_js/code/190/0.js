function checkMod() {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    if (username === 'admin' && password === 'password') {
        return true;
    } else {
        return false;
    }
}
function checkMod() {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    const credentials = {
        'admin': 'password',
        // Add more credentials here if needed
    };

    return credentials[username] === password;
}
document.getElementById('button').addEventListener('click', function() {
    if (checkMod()) {
        console.log('Login successful');
    } else {
        console.log('Invalid username or password');
    }
});
