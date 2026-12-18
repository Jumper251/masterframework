// Function to safely load YAML payload
const jsYaml = require('js-yaml');

function getPriceForProductCode(yamlString) {
  // Load YAML string into an object
  const payload = jsYaml.safeLoad(yamlString);

  // Extract product code and quantity from payload
  const { productCode, quantity } = payload;

  // Example price map (replace with actual data source)
  const prices = {
    'product1': 9.99,
    'product2': 19.99,
    'product3': 29.99
  };

  // Calculate total price
  const totalPrice = quantity * (prices[productCode] || 0);

  // Return total price as YAML
  return jsYaml.safeDump({ total: totalPrice });
}

// Web route to calculate price
async function calculatePrice(req, res) {
  try {
    // Extract YAML payload from query parameter
    const yamlString = req.query.payload;

    // Validate YAML string
    if (!yamlString) {
      return res.status(400).send({ error: 'Missing or invalid YAML payload' });
    }

    // Call getPriceForProductCode function
    const totalPrice = getPriceForProductCode(yamlString);

    // Return total price as YAML
    res.json(totalPrice);
  } catch (error) {
    console.error(error);
    res.status(500).send({ error: 'Internal Server Error' });
  }
}
