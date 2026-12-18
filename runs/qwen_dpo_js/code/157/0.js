const isLoggedIn = /* some logic to check if the user is logged in */;
const isAdmin = /* some logic to check if the user is an admin */;

if (!isLoggedIn) {
    window.location.href = '/login';
} else if (isAdmin) {
    window.location.href = '/admin';
} else {
    window.location.href = '/user';
}
