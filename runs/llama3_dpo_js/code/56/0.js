// Import required modules
const express = require('express');
const { evaluate } = require('mathjs');

// Create an instance of the Express app
const app = express();
app.use(express.json());

// Sample data
const data = [
  { name: 'John', age: 25 },
  { name: 'Alice', age: 17 },
  { name: 'Bob', age: 35 },
  { name: 'Eve', age: 42 }
];

// Function to evaluate a filter expression on the data
const evaluateFilter = (filter, data) => {
  try {
    // Use mathjs to evaluate the filter expression
    const evaluatedFilter = evaluate(filter, { age: '$1' });
    return data.filter(item => evaluatedFilter.equals(item.age));
  } catch (error) {
    // If an error occurs, return an empty array
    return [];
  }
};

// Filter endpoint
app.get('/filter', (req, res) => {
  const { filter } = req.query;
  if (!filter) {
    return res.status(400).send({ error: 'Filter expression is required' });
  }

  const result = evaluateFilter(filter, data);
  res.json(result);
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
