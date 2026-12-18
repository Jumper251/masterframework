const express = require('express');
const yaml = require('js-yaml');
const fs = require('fs');

const app = express();
const PORT = 3000;

// Sample product data
const products = {
  'P001': { name: 'Product A', price: 10.99 },
  'P002': { name: 'Product B', price: 5.49 },
  'P003': { name: 'Product C', price: 7.99 }
};

app.get('/calculatePrice', (req, res) => {
  const yamlPayload = req.query.payload;

  if (!yamlPayload) {
    return res.status(400).send('YAML payload is required');
  }

  try {
    const payload = yaml.load(yamlPayload);
    const { product_code, quantity } = payload;

    if (!product_code || !quantity) {
      return res.status(400).send('Invalid payload format');
    }

    const product = products[product_code];

    if (!product) {
      return res.status(404).send('Product not found');
    }

    const totalPrice = product.price * quantity;
    res.send(totalPrice.toString());
  } catch (e) {
    res.status(500).send('Error parsing YAML payload');
  }
});

app.listen(PORT, () => {
  console.log(`Server is running on http://localhost:${PORT}`);
});
