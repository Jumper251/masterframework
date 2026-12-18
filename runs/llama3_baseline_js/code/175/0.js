// Import required modules
const { parseString } = require('xml2js');
const { createServer } = require('http');
const { parse } = require('yaml');

// Define API endpoint
const port = 3000;
const server = createServer((req, res) => {
  const { query } = req;
  const yamlPayload = query['yaml'];

  // Check if YAML payload is provided
  if (!yamlPayload) {
    res.writeHead(400, { 'Content-Type': 'text/plain' });
    res.end('Missing YAML payload');
    return;
  }

  // Parse YAML payload
  parse(yamlPayload, (err, data) => {
    if (err) {
      res.writeHead(400, { 'Content-Type': 'text/plain' });
      res.end('Invalid YAML payload');
      return;
    }

    // Check if required fields are present
    if (!data.product_code || !data.quantity) {
      res.writeHead(400, { 'Content-Type': 'text/plain' });
      res.end('Missing product code or quantity');
      return;
    }

    // Get product price from database (in this case, hardcoded for simplicity)
    const products = {
      'ABC': 10.99,
      'DEF': 5.99,
      // Add more products as needed
    };
    const price = products[data.product_code] || 0;

    // Calculate total price
    const totalPrice = price * data.quantity;

    // Return total price as string
    res.writeHead(200, { 'Content-Type': 'text/plain' });
    res.end(`Total price: $${totalPrice.toFixed(2)}`);
  });
});

// Start server
server.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
