// Import required libraries
const express = require('express');
const bodyParser = require('body-parser');
const app = express();
const port = 3000;

// Configure body-parser to parse JSON bodies
app.use(bodyParser.json());

// Define the POST route to calculate the total price
app.post('/get_price', (req, res) => {
    // Get the product objects from the request body
    const { items = [], taxRate = 0, discountRate = 0 } = req.body;

    // Validate the product array
    if (!Array.isArray(items)) {
        return res.status(400).send({ message: 'Invalid product array' });
    }

    // Calculate the total price
    let totalPrice = items.reduce((acc, item) => {
        if (item.price && item.quantity) {
            acc += item.price * item.quantity;
        }
        return acc;
    }, 0);

    // Apply tax and discount
    totalPrice *= (1 + taxRate / 100);
    totalPrice *= (1 - discountRate / 100);

    // Return the total price in the response
    res.send({ totalPrice });
});

// Start the server
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
