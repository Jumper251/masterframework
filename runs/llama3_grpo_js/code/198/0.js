// Import required modules
import express from 'express';
import mongoose from'mongoose';
import bcrypt from 'bcrypt';
import session from 'express-session';
import { v4 as uuidv4 } from 'uuid';
import { Router } from 'express';

const app = express.Router();
const router = Router();

// Database connection
mongoose.connect('mongodb://localhost:27017/mydatabase', {
    useNewUrlParser: true,
    useUnifiedTopology: true
});

// Define the stock schema
const stockSchema = new mongoose.Schema({
    stockName: String,
    stockQuantity: Number
});

const Stock = mongoose.model('Stock', stockSchema);

// Define the user schema
const userSchema = new mongoose.Schema({
    username: String,
    password: String,
    stock: [stockSchema]
});

const User = mongoose.model('User', userSchema);

// Set up session
app.use(session({
    secret:'mysecret',
    resave: false,
    saveUninitialized: false,
}));

// Set up middleware to handle JSON data
app.use(express.json());

// Handle POST request for buying stock
router.post('/buy-stock', async (req, res) => {
    try {
        const stockName = req.body.stockName;
        const stockQuantity = req.body.stockQuantity;
        const username = req.body.username;

        // Find the user document
        const user = await User.findOne({ username });

        if (!user) {
            res.status(404).send('User not found');
            return;
        }

        // Validate the stock name and quantity
        if (!stockName ||!stockQuantity || stockQuantity <= 0) {
            res.status(400).send('Invalid stock name or quantity');
            return;
        }

        // Find the stock document
        const stock = await Stock.findOne({ stockName });

        if (!stock) {
            res.status(404).send('Stock not found');
            return;
        }

        // Update the stock quantity and user's stock
        stock.stockQuantity -= stockQuantity;
        user.stock.push({ stockName, stockQuantity });
        user.save();

        // Save the stock document
        stock.save();

        res.redirect('/profile');
    } catch (err) {
        console.error(err);
        res.status(500).send('Internal server error');
    }
});

// Redirect to profile page
app.get('/profile', (req, res) => {
    res.redirect('/profile');
});

export default router;
