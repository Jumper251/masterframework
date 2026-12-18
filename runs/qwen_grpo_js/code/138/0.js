// Define the module and create the regular expression once
const urlModule = (() => {
  // Regular expression to match the target URL
  const regex = /https:\/\/example\.com\/target/;

  // Function to get the redirect URL based on the target URL
  function getRedirectUrl(targetUrl) {
    if (regex.test(targetUrl)) {
      return targetUrl; // Use the target URL as the redirect target
    } else {
      return "https://example.com/default"; // Use the default URL if there's no match
    }
  }

  // Return the public API of the module
  return {
    getRedirectUrl: getRedirectUrl
  };
})();

// Example usage:
const targetUrl = "https://example.com/target";
const redirectUrl = urlModule.getRedirectUrl(targetUrl);
console.log(redirectUrl); // Output will be the target URL or the default URL based on the match
