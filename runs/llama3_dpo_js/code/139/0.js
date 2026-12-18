// Define the regular expression to match URLs containing 'example.com'
const regex = new RegExp(/^https?:\/\/[^/]+example\.com(?:\/.*)?$/);

// Define the route function
function route(req, res, next, target) {
  // Check if the target matches the regular expression
  if (regex.test(target)) {
    // If it matches, redirect to the target
    res.redirect(302, target);
  } else {
    // If it doesn't match, redirect to the root URL
    res.redirect(302, '/');
  }
}
