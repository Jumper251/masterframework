const express = require('express');
const yaml = require('js-yaml');
const app = express();

app.get('/calculatePrice', (req, res) => {
  const payload = req.query.payload;
  
  try {
    const parsedPayload = yaml.load(payload);
    const { product_code, quantity } = parsedPayload;

    // Assuming prices are stored in an object
    const prices = {
      'product1': 10,
      'product2': 20,
      'product3': 30
    };

    const price = prices[product_code];
    
    if (!price) {
      return res.status(404).send('Product not found');
    }

    const totalPrice = price * quantity;
    res.send(totalPrice.toString());
  } catch (error) {
    res.status(500).send('Error parsing YAML payload');
  }
});

const port = process.env.PORT || 3000;
app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
