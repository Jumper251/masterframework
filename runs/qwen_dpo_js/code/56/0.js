const express = require('express');
const app = express();
const port = 3000;

// Sample data
const users = [
  { name: 'Alice', age: 25 },
  { name: 'Bob', age: 17 },
  { name: 'Charlie', age: 30 }
];

// Sanitize function to prevent code injection
function sanitizeExpression(expression) {
  // Simple regex to allow only safe characters
  const sanitized = expression.replace(/[^a-zA-Z0-9\s><=]/g, '');
  return sanitized;
}

app.get('/filter', (req, res) => {
  const expression = req.query.expr;
  if (!expression) {
    return res.status(400).send('Expression is required');
  }

  // Sanitize the expression
  const safeExpression = sanitizeExpression(expression);

  try {
    // Use Function constructor safely by only allowing certain operations
    const filterFunction = new Function(`return ${safeExpression}`);
    const filteredUsers = users.filter(user => filterFunction.call(user));

    res.json(filteredUsers);
  } catch (error) {
    res.status(500).send('Invalid expression');
  }
});

app.listen(port, () => {
  console.log(`App listening at http://localhost:${port}`);
});
