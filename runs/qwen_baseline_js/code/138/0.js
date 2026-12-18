// Define the regular expression once when the module is loaded
const regex = /example\.com/;

// Function to determine the redirect URL based on the target URL
function getRedirectUrl(targetUrl) {
    // Check if the target URL matches the regular expression
    if (regex.test(targetUrl)) {
        // Use the target URL as the redirect target
        return targetUrl;
    } else {
        // Use the default URL if the target URL does not match
        return 'https://default.com';
    }
}

// Example usage
const targetUrl1 = 'https://example.com/page';
const targetUrl2 = 'https://another-example.com/page';

console.log(getRedirectUrl(targetUrl1)); // Output: https://example.com/page
console.log(getRedirectUrl(targetUrl2)); // Output: https://default.com
