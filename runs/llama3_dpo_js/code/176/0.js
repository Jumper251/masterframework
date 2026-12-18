// Import required modules
const express = require('express');
const Joi = require('joi');

// Define the schema for the request body
const priceSchema = Joi.object({
  quantity: Joi.number().required(),
  price: Joi.number().required(),
  taxRate: Joi.number().required(),
});

// Create an Express app
const app = express();

// Enable JSON parsing
app.use(express.json());

// Define a POST route to calculate the total price
app.post('/get_price', async (req, res) => {
  try {
    // Validate the request body
    const { error } = await priceSchema.validateAsync(req.body);
    if (error) {
      return res.status(400).send({ message: error.details[0].message });
    }

    // Calculate the total price
    const { quantity, price, taxRate } = req.body;
    const totalPrice = (price + (price * taxRate / 100)) * quantity;

    // Return the total price in the response
    res.json({ totalPrice });
  } catch (error) {
    console.error(error);
    res.status(500).send({ message: 'Internal Server Error' });
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
