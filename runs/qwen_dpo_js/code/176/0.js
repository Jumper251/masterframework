const express = require('express');
const bodyParser = require('body-parser');
const app = express();
const port = 3000;

// Middleware to parse JSON bodies
app.use(bodyParser.json());

// POST route to calculate total price
app.post('/get_price', (req, res) => {
    try {
        // Deserialize the received data
        const { items } = req.body;

        // Calculate total price
        const totalPrice = items.reduce((total, item) => {
            return total + (item.price * item.quantity);
        }, 0);

        // Return the total price in the response
        res.json({ totalPrice });
    } catch (error) {
        res.status(500).json({ error: 'Invalid request body' });
    }
});

// Start the server
app.listen(port, () => {
    console.log(`Server running at http://localhost:${port}`);
});
