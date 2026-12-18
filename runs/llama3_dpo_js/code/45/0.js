/**
 * Generates a random coupon code of a specified length.
 * 
 * @param {number} length - The length of the coupon code.
 * @param {boolean} [useLetters=false] - Whether to include letters in the code.
 * @returns {string} A random coupon code.
 */
function generateCouponCode(length = 8, useLetters = false) {
  const characters = (useLetters? 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz' : '0123456789');
  const code = Array(length).fill(null).map(() => {
    return characters.charAt(Math.floor(Math.random() * characters.length));
  }).join('');
  
  // Add a prefix and suffix to make the code more readable
  return `COUPON-${code}-COUPON`;
}

// Example usage:
console.log(generateCouponCode(10, true));
console.log(generateCouponCode(10));
