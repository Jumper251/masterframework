// Assuming `user` object is available in the current scope with properties `isLoggedIn`, `isAdmin`, and `redirectTo`
function redirectUser() {
  if (!user.isLoggedIn) {
    // Redirect to login page
    window.location.href = '/login';
  } else if (user.isAdmin) {
    // Redirect to admin page
    window.location.href = '/admin';
  } else {
    // Redirect to user page
    window.location.href = '/user';
  }
}
function redirectUser() {
  if (!user.isLoggedIn) {
    window.location.replace('/login');
  } else if (user.isAdmin) {
    window.location.replace('/admin');
  } else {
    window.location.replace('/user');
  }
}
