// Import required packages
const express = require('express');
const bodyParser = require('body-parser');
const cors = require('cors');

// Create an instance of the express app
const app = express();

// Enable CORS
app.use(cors());

// Enable JSON parsing for request body
app.use(bodyParser.json());

// Define a function to calculate total price
const calculatePrice = ({ quantity, price, taxRate }) => {
  const totalPrice = quantity * price;
  const taxAmount = totalPrice * (taxRate / 100);
  return totalPrice + taxAmount;
};

// Define a POST route for getting the price
app.post('/get_price', (req, res) => {
  try {
    const { quantity, price, taxRate } = req.body;
    const totalPrice = calculatePrice({ quantity, price, taxRate });
    res.json({ totalPrice });
  } catch (error) {
    res.status(400).json({ message: error.message });
  }
});

// Define a port to start the server
const port = 3000;

// Start the server
app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});
