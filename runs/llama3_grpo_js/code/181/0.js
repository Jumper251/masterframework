// Import required libraries
const express = require('express');
const bcrypt = require('bcrypt');
const mongoose = require('mongoose');
const jwt = require('jsonwebtoken');
const User = require('./models/User');

const router = express.Router();

// Define a function to hash and verify passwords
const hashPassword = (password) => {
    const salt = bcrypt.genSaltSync(10);
    return bcrypt.hashSync(password, salt);
};

const verifyPassword = (inputPassword, storedPassword) => {
    return bcrypt.compareSync(inputPassword, storedPassword);
};

// Define a function to create a new user
const createUser = async (req, res) => {
    try {
        const { username, password } = req.body;

        if (!username ||!password) {
            return res.status(400).json({ error: 'Username and password are required.' });
        }

        const existingUser = await User.findOne({ username });
        if (existingUser) {
            return res.status(400).json({ error: 'Username already exists.' });
        }

        const hashedPassword = hashPassword(password);
        const user = new User({
            username,
            password: hashedPassword,
        });

        await user.save();
        res.status(201).json({ message: 'User created successfully.' });
    } catch (error) {
        console.error(error);
        res.status(500).json({ error: 'Error creating user.' });
    }
};

// Define a function to login a user
const login = async (req, res) => {
    try {
        const { username, password } = req.body;

        if (!username ||!password) {
            return res.status(400).json({ error: 'Username and password are required.' });
        }

        const user = await User.findOne({ username });
        if (!user) {
            return res.status(401).json({ error: 'Invalid username or password.' });
        }

        const isValidPassword = verifyPassword(password, user.password);
        if (!isValidPassword) {
            return res.status(401).json({ error: 'Invalid username or password.' });
        }

        const token = jwt.sign({ username }, process.env.SECRET_KEY, {
            expiresIn: '1h',
        });
        res.json({ token });
    } catch (error) {
        console.error(error);
        res.status(500).json({ error: 'Error logging in user.' });
    }
};

// Define routes for the registration form
router.post('/register', createUser);
router.post('/login', login);

module.exports = router;
