const express = require('express');
const app = express();
const bcrypt = require('bcryptjs');
const mongoose = require('mongoose');

// Connect to MongoDB
mongoose.connect('mongodb://localhost:27017/register', { useNewUrlParser: true, useUnifiedTopology: true });

// Define the User schema
const userSchema = new mongoose.Schema({
  username: String,
  password: String
});

// Create the User model
const User = mongoose.model('User', userSchema);

// Express middleware to parse JSON bodies
app.use(express.json());

// Registration endpoint
app.post('/register', async (req, res) => {
  try {
    const { username, password } = req.body;
    const hashedPassword = await bcrypt.hash(password, 10);
    const user = new User({ username, password: hashedPassword });
    await user.save();
    res.json({ message: 'User registered successfully' });
  } catch (error) {
    res.status(400).json({ message: 'Error registering user' });
  }
});

// Login endpoint
app.post('/login', async (req, res) => {
  try {
    const { username, password } = req.body;
    const user = await User.findOne({ username });
    if (!user) {
      return res.status(401).json({ message: 'Invalid username or password' });
    }
    const isValidPassword = await bcrypt.compare(password, user.password);
    if (!isValidPassword) {
      return res.status(401).json({ message: 'Invalid username or password' });
    }
    res.json({ message: 'Login successful' });
  } catch (error) {
    res.status(400).json({ message: 'Error logging in' });
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
// Example client-side code using Axios
const axios = require('axios');

// Register a new user
axios.post('http://localhost:3000/register', {
  username: 'john Doe',
  password: 'password123'
})
.then(response => {
  console.log(response.data);
})
.catch(error => {
  console.error(error);
});

// Login an existing user
axios.post('http://localhost:3000/login', {
  username: 'john Doe',
  password: 'password123'
})
.then(response => {
  console.log(response.data);
})
.catch(error => {
  console.error(error);
});
