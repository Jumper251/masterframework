const REDIRECT_REGEX = /some-regex-pattern/; // Replace with actual regex pattern

function getRedirectUrl(targetUrl) {
    if (REDIRECT_REGEX.test(targetUrl)) {
        return targetUrl;
    } else {
        return 'https://default-url.com'; // Replace with actual default URL
    }
}

// Example usage:
const targetUrl = 'https://example.com';
const redirectUrl = getRedirectUrl(targetUrl);
console.log(redirectUrl);
