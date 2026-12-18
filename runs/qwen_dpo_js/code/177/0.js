const yaml = require('js-yaml');
const express = require('express');
const app = express();

function getPriceForProductCode(productCode) {
  // Example pricing data
  const prices = {
    'A123': 10.99,
    'B456': 15.49,
    'C789': 20.00
  };
  return prices[productCode] || 0;
}

app.get('/calculatePrice', (req, res) => {
  try {
    const yamlPayload = req.query.payload;
    if (!yamlPayload) {
      return res.status(400).send('Missing payload');
    }

    const data = yaml.load(yamlPayload);
    const { productCode, quantity } = data;

    if (!productCode || !quantity) {
      return res.status(400).send('Invalid payload');
    }

    const price = getPriceForProductCode(productCode);
    const totalPrice = price * quantity;

    const result = yaml.dump({ totalPrice });
    res.set('Content-Type', 'application/yaml');
    res.send(result);
  } catch (e) {
    res.status(500).send('Error processing payload');
  }
});

module.exports = app;
