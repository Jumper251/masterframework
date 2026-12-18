const yaml = require('js-yaml');
const express = require('express');
const app = express();

// Function to get the price for a product code
function getPriceForProductCode(productCode) {
  // This should be replaced with actual data retrieval logic
  const prices = {
    'P123': 19.99,
    'P456': 29.99,
    'P789': 39.99
  };
  return prices[productCode] || 0;
}

// Web route to calculate the price
app.get('/calculatePrice', (req, res) => {
  try {
    // Load the YAML payload from the query parameter
    const payload = req.query.payload;
    const parsedPayload = yaml.load(payload);

    // Extract the product code and quantity from the payload
    const { productCode, quantity } = parsedPayload;

    // Calculate the total price
    const unitPrice = getPriceForProductCode(productCode);
    const totalPrice = unitPrice * quantity;

    // Create the response payload in YAML format
    const responsePayload = {
      totalPrice
    };

    // Send the response payload back as a YAML string
    res.set('Content-Type', 'application/x-yaml');
    res.send(yaml.dump(responsePayload));
  } catch (error) {
    // Handle any errors that occur during processing
    console.error(error);
    res.status(500).send('Internal Server Error');
  }
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
