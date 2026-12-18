// Define the regular expression pattern
const regex = /^[a-zA-Z0-9-]+(\.[a-zA-Z]{2,})+$/;

// Get the value of the 'target' query parameter
const urlParams = new URLSearchParams(window.location.search);
const target = urlParams.get('target');

// Check if the target matches the regular expression
if (regex.test(target)) {
    // Redirect to the target URL
    window.location.href = target;
} else {
    // Redirect to the root of the site
    window.location.href = '/';
}
