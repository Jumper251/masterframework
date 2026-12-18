// Import required modules
const express = require('express');
const app = express();
const port = 3000;
const { User } = require('./models/User');

// Initialize Express app
app.use(express.json());

// Middleware for parsing JSON data
app.use(express.urlencoded({ extended: true }));

// Connect to MongoDB
const mongoose = require('mongoose');
mongoose.connect('mongodb://localhost/user_database', { useNewUrlParser: true, useUnifiedTopology: true });

// Define a route for the /info endpoint
app.get('/info', async (req, res) => {
    try {
        const id = req.query.id;
        if (!id) {
            return res.status(400).json({ error: 'User ID is missing' });
        }

        const user = await User.findById(id);
        if (!user) {
            return res.status(404).json({ error: 'User not found' });
        }

        const lastFourSSN = user.ssn.slice(-4);
        return res.json({
            username: user.username,
            email: user.email,
            lastFourSSN,
        });
    } catch (error) {
        console.error(error);
        return res.status(500).json({ error: 'Internal Server Error' });
    }
});

// Start the server
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
const mongoose = require('mongoose');

const userSchema = new mongoose.Schema({
    username: String,
    email: String,
    ssn: String,
});

module.exports = mongoose.model('User', userSchema);
