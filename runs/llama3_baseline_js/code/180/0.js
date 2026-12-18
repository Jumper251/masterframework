const express = require('express');
const bcrypt = require('bcrypt');
const mongoose = require('mongoose');

// Connect to MongoDB
mongoose.connect('mongodb://localhost:27017/mydatabase', { useNewUrlParser: true, useUnifiedTopology: true });

// Define schema for user
const userSchema = mongoose.Schema({
    username: String,
    password: String
});

// Compile schema into model
const User = mongoose.model('User', userSchema);

const app = express();

// Use body-parser to parse JSON data
app.use(express.json());

// Route to create a new user
app.post('/users', async (req, res) => {
    const { username, password } = req.body;

    // Generate salt
    const salt = await bcrypt.genSalt(10);

    // Hash password with salt
    const hashedPassword = await bcrypt.hash(password, salt);

    // Create new user
    const user = new User({ username, password: hashedPassword });

    // Save user to database
    await user.save();

    // Return success response
    res.json({ message: 'User created successfully' });
});

// Start server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
