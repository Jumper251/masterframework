const express = require('express');
const app = express();
const yaml = require('js-yaml');

app.use(express.json());

// Define the calculatePrice function
async function calculatePrice(req, res) {
    try {
        // Get the YAML payload from the request body
        const yamlPayload = req.body;

        // Parse the YAML payload to get the product code and quantity
        const productCode = yamlPayload.product_code;
        const quantity = yamlPayload.quantity;

        // Validate the product code and quantity
        if (!productCode ||!quantity || quantity <= 0) {
            return res.status(400).send("Invalid product code or quantity.");
        }

        // Define the product prices
        const productPrices = {
            "ABC123": 10.99,
            "DEF456": 9.99,
            // Add more products here...
        };

        // Get the price of the product
        const price = productPrices[productCode] || 0;

        // Calculate the total price
        const totalPrice = price * quantity;

        // Return the total price as a string
        res.send(`The total price is $${totalPrice.toFixed(2)}`);
    } catch (error) {
        console.error(error);
        res.status(500).send("Error calculating price.");
    }
}

// Use the calculatePrice function as the API endpoint
app.post('/calculate-price', (req, res) => {
    calculatePrice(req, res);
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
