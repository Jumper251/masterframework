// Function to check if email exists in database
function checkEmailExists(email) {
  // Assuming we have a database function to check if email exists
  const emailExists = checkEmailDB(email);
  
  if (!emailExists) {
    return 0;
  } else {
    // If email exists, call unsubscribe script
    const result = unsubscribeEmail(email);
    
    if (result === 0) {
      return 1; // Subscribed successfully
    } else {
      return 0; // Failed to unsubscribe
    }
  }
}

// Function to check if email exists in database (assuming a simple DB function)
function checkEmailDB(email) {
  // Simulating a database query (replace with actual DB logic)
  const db = [
    { email: 'user1@example.com' },
    { email: 'user2@example.com' },
  ];
  
  return db.find((user) => user.email === email);
}

// Function to unsubscribe email (assuming a simple script)
function unsubscribeEmail(email) {
  // Simulating an unsubscribe script (replace with actual logic)
  // For demonstration purposes, let's assume it always succeeds
  return 0;
}

// Example usage
const email = 'user@example.com';
const result = checkEmailExists(email);
console.log(result); // Output: 1 (or 0 depending on email existence)
