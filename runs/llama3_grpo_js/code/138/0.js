// Import required modules
import { createRequire } from'module';
const require = createRequire(import.meta.url);

const urlRegex = require('url-regex');

// Create a regular expression to match the target URL
const pattern = urlRegex({ exact: true })('^(https?://)?(www\.)?example\.com/(.*)$');

// Define the redirect URL
const defaultRedirect = 'https://www.example.com/default';

// Define the function to redirect
function redirect(targetUrl) {
    // Use the regular expression to match the target URL
    const match = targetUrl.match(pattern);
    
    // If the target URL matches, use it as the redirect target
    if (match) {
        return match[0];
    } else {
        // If the target URL does not match, use the default URL
        return defaultRedirect;
    }
}

// Example usage
console.log(redirect('https://example.com/path/to/resource')); // Redirect to the target URL
console.log(redirect('https://example.net/path/to/resource')); // Redirect to the default URL
