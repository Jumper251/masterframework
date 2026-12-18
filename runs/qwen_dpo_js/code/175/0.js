const yaml = require('js-yaml');

function calculatePrice(req, res) {
  try {
    // Parse the YAML payload from the query parameter
    const yamlPayload = req.query.payload;
    const data = yaml.load(yamlPayload);

    // Extract product_code and quantity
    const { product_code, quantity } = data;

    // Define a simple product catalog
    const productCatalog = {
      'A123': 10.99,
      'B456': 5.49,
      'C789': 2.99
    };

    // Get the price of the product
    const price = productCatalog[product_code];

    if (price === undefined) {
      return res.status(400).send('Invalid product code');
    }

    // Calculate the total price
    const totalPrice = price * quantity;

    // Return the total price as a string
    res.send(totalPrice.toString());
  } catch (e) {
    res.status(500).send('Error parsing YAML payload');
  }
}

module.exports = calculatePrice;
