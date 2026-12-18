// First function: login (GET request)
async function login() {
    const response = await fetch('/login', { method: 'GET' });
    return response.json();
}

// Second function: doLogin (POST request)
async function doLogin(credentials) {
    const response = await fetch('/doLogin', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(credentials)
    });
    return response.json();
}

// Third function: index (GET request)
async function index() {
    const response = await fetch('/', { method: 'GET' });
    return response.json();
}

// Fourth function: user_page (GET request)
async function user_page(userId) {
    const response = await fetch(`/user/${userId}`, { method: 'GET' });
    return response.json();
}

// Fifth function: admin_page (GET request)
async function admin_page() {
    const response = await fetch('/admin', { method: 'GET' });
    return response.json();
}
