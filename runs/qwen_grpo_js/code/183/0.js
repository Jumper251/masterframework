// Assuming you have a Node.js environment with Express and bcrypt installed

const express = require('express');
const bcrypt = require('bcrypt');
const app = express();

app.use(express.json());

app.post('/register', async (req, res) => {
  const { username, password } = req.body;

  // Hash the password
  const hashedPassword = await bcrypt.hash(password, 10);

  // Insert the username and hashed password into the database
  // This is just a placeholder for actual database interaction
  console.log(`User ${username} registered with hashed password: ${hashedPassword}`);

  res.status(201).send('Registration successful!');
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
