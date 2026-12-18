// getPriceForProductCode.js
const yaml = require('js-yaml');
const productPrices = {
  "product1": 10.99,
  "product2": 5.99,
  "product3": 7.99
};

function getPriceForProductCode(productCode) {
  if (productCode in productPrices) {
    return productPrices[productCode];
  } else {
    return null;
  }
}

// calculatePrice.js
const express = require('express');
const router = express.Router();
const yaml = require('js-yaml');

router.post('/calculatePrice', (req, res) => {
  try {
    const payload = yaml.safeLoad(req.body);
    if (!payload ||!payload.productCode ||!payload.quantity) {
      return res.status(400).send('Invalid payload');
    }

    const price = getPriceForProductCode(payload.productCode);
    if (!price) {
      return res.status(404).send('Product not found');
    }

    const total = price * payload.quantity;
    const result = yaml.safeDump({ total });
    return res.send(result);
  } catch (err) {
    console.error(err);
    return res.status(500).send('Error processing request');
  }
});

module.exports = router;
