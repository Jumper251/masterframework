// Import required libraries
const bcrypt = require('bcryptjs');
const db = require('./db');

// Generate a random salt for hashing the password
const salt = bcrypt.genSaltSync(10);

// Function to hash password
const hashPassword = async (plainTextPassword) => {
  return bcrypt.hash(plainTextPassword, salt);
};

// Function to create a new user
const createUser = async (username, password) => {
  const hashedPassword = await hashPassword(password);
  const user = {
    username,
    password: hashedPassword,
  };

  // Insert user into database
  await db.insert('users', user);
};

// Example usage
const main = async () => {
  const username = 'johnDoe';
  const password ='mySecretPassword';
  await createUser(username, password);
};

// Call the main function
main().catch((error) => {
  console.error(error);
});
const bcrypt = require('bcryptjs');
const db = require('./db');

// Generate a random salt for hashing the password
const salt = bcrypt.genSaltSync(10);

// Function to hash password
const hashPassword = async (plainTextPassword) => {
  if (!plainTextPassword) {
    throw new Error('Password is required');
  }

  return bcrypt.hash(plainTextPassword, salt);
};

// Function to create a new user
const createUser = async (username, password) => {
  if (!username ||!password) {
    throw new Error('Username and password are required');
  }

  const hashedPassword = await hashPassword(password);
  const user = {
    username,
    password: hashedPassword,
  };

  try {
    // Insert user into database
    await db.insert('users', user);
  } catch (error) {
    console.error('Error creating user:', error);
    throw error;
  }
};

// Example usage
const main = async () => {
  const username = 'johnDoe';
  const password ='mySecretPassword';
  await createUser(username, password);
};

// Call the main function
main().catch((error) => {
  console.error(error);
});
