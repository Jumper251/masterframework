// Get the form elements
const stockNameInput = document.getElementById('stock-name');
const stockQuantityInput = document.getElementById('stock-quantity');
const username = document.getElementById('username').value;

// Get the buy order button
const buyOrderButton = document.getElementById('buy-order-button');

// Add event listener to the buy order button
buyOrderButton.addEventListener('click', async (e) => {
  e.preventDefault();

  // Get the stock name and quantity from the input fields
  const stockName = stockNameInput.value;
  const stockQuantity = stockQuantityInput.value;

  // Check if the input fields are valid
  if (!stockName || !stockQuantity || isNaN(stockQuantity)) {
    alert('Please enter a valid stock name and quantity.');
    return;
  }

  // Create a new order object
  const order = {
    username,
    stockName,
    stockQuantity,
  };

  try {
    // Send a POST request to the server to create a new order
    const response = await fetch('/api/orders', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(order),
    });

    // Check if the order was created successfully
    if (response.ok) {
      // Redirect the user to their profile page
      window.location.href = `/profile/${username}`;
    } else {
      // Display an error message
      alert('Failed to create order. Please try again later.');
    }
  } catch (error) {
    // Display an error message
    alert('Failed to create order. Please try again later.');
  }
});
// Server-side code (using Node.js and Express)
const express = require('express');
const app = express();
const db = require('./db');

app.use(express.json());

// Create a new order
app.post('/api/orders', async (req, res) => {
  const order = req.body;
  const { username, stockName, stockQuantity } = order;

  // Insert the order into the database
  const result = await db.query(`INSERT INTO orders (username, stock_name, stock_quantity) VALUES (?, ?, ?)`, [username, stockName, stockQuantity]);

  // Check if the order was created successfully
  if (result.affectedRows === 1) {
    // Return a success response
    res.status(201).send({ message: 'Order created successfully.' });
  } else {
    // Return an error response
    res.status(500).send({ message: 'Failed to create order.' });
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
