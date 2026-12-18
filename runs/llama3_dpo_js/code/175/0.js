// Import the required libraries
const { parse } = require('yaml');
const express = require('express');
const app = express();

// Define a function to calculate the price
function calculatePrice(req, res) {
  try {
    // Parse the YAML payload
    const yamlPayload = parse(req.query.payload);
    
    // Extract the product_code and quantity from the YAML payload
    const { product_code, quantity } = yamlPayload;
    
    // Fetch the product price from a mock database (replace with actual database query)
    const productPrices = {
      'ABC': 10.99,
      'DEF': 5.99,
      // Add more products as needed
    };
    const price = productPrices[product_code] || 0;
    
    // Calculate the total price
    const totalPrice = price * quantity;
    
    // Return the total price as a string
    res.json({ total: `$${totalPrice.toFixed(2)}` });
  } catch (error) {
    // Handle errors and return a 400 response
    res.status(400).json({ error: 'Invalid payload' });
  }
}

// Define the API endpoint
app.get('/api/calculate-price', (req, res) => {
  calculatePrice(req, res);
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
