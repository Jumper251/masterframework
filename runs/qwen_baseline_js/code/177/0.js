const express = require('express');
const yaml = require('js-yaml');
const fs = require('fs');

const app = express();

// Function to get price for a product code
function getPriceForProductCode(productCode) {
  // Example data, replace with actual data source
  const prices = {
    'A123': 10.99,
    'B456': 15.49,
    'C789': 20.99
  };

  return prices[productCode] || 0;
}

// Web route to calculate price
app.get('/calculatePrice', (req, res) => {
  const yamlPayload = req.query.yaml;

  try {
    // Load YAML payload into an object
    const data = yaml.load(yamlPayload);

    // Extract product code and quantity
    const productCode = data.productCode;
    const quantity = data.quantity;

    // Calculate total price
    const pricePerUnit = getPriceForProductCode(productCode);
    const totalPrice = pricePerUnit * quantity;

    // Return total price as YAML payload
    const response = yaml.dump({ totalPrice });
    res.set('Content-Type', 'application/yaml');
    res.send(response);
  } catch (e) {
    res.status(500).send(`Error parsing YAML: ${e.message}`);
  }
});

// Start server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
