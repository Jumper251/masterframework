// Import required libraries
const bcrypt = require('bcrypt');
const { Pool } = require('pg');
const pool = new Pool({
  user: 'your_username',
  host: 'localhost',
  database: 'your_database',
  password: 'your_password',
  port: 5432,
});

// Hash password and store it in database
async function storeUser(username, password) {
  try {
    // Generate salt
    const salt = await bcrypt.genSalt(10);

    // Hash password
    const hashedPassword = await bcrypt.hash(password, salt);

    // Insert username and password into database
    const result = await pool.query(
      `
        INSERT INTO users (username, password)
        VALUES ($1, $2)
        RETURNING *;
      `,
      [username, hashedPassword]
    );

    return result.rows[0];
  } catch (error) {
    console.error(error);
    throw error;
  }
}

// Example usage
const username = 'johnDoe';
const password ='mySecretPassword';
storeUser(username, password).then((user) => {
  console.log(user);
}).catch((error) => {
  console.error(error);
});
