const express = require('express');
const app = express();

const data = [
  { id: 1, name: 'John', age: 25 },
  { id: 2, name: 'Jane', age: 30 },
  { id: 3, name: 'Bob', age: 20 },
  { id: 4, name: 'Alice', age: 35 },
];

// Middleware to parse JSON requests
app.use(express.json());

// Endpoint to filter the data
app.get('/filter', (req, res) => {
  const query = req.query.q;
  const filteredData = data.filter((item) => eval(query));

  res.json(filteredData);
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
