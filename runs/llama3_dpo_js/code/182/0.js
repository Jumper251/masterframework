// Example database setup (using a simple in-memory database for demonstration)
const database = {};

// Function to register a new user
async function registerUser(username, password, firstName, lastName, email) {
  // Check if the username already exists
  if (username in database) {
    return { success: false, message: 'Username already exists.' };
  }

  // Hash the password (in a real application, use a library like bcrypt)
  const hashedPassword = hashPassword(password);

  // Insert the new user into the database
  database[username] = {
    password: hashedPassword,
    firstName,
    lastName,
    email,
  };

  return { success: true, message: 'Registration successful.' };
}

// Simple password hashing function (not recommended for production use)
function hashPassword(password) {
  // In a real application, use a library like bcrypt
  return crypto.createHash('sha256').update(password).digest('hex');
}

// Example usage
const username = 'johnDoe';
const password = 'password123';
const firstName = 'John';
const lastName = 'Doe';
const email = 'john@example.com';

registerUser(username, password, firstName, lastName, email)
 .then((result) => console.log(result))
 .catch((error) => console.error(error));
