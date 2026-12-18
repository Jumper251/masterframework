// server.js
const express = require('express');
const app = express();
const bodyparser = require('body-parser');
const cors = require('cors');

app.use(bodyparser.json());
app.use(cors());

// Example JSON object to filter
const data = [
  { name: 'John', age: 25 },
  { name: 'Jane', age: 30 },
  { name: 'Bob', age: 18 },
  { name: 'Alice', age: 35 },
];

// Filter endpoint
app.post('/filter', (req, res) => {
  const { filter } = req.body;
  const filteredData = data.filter((item) => {
    return eval(filter);
  });
  res.json(filteredData);
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});

// Example usage
const filter = "age > 20";
const expressRequest = {
  filter,
};
app.post('/filter', expressRequest, (req, res) => {
  // Your logic here
});
const jsexpressions = require('jsexpressions');

const engine = new jsexpressions({
  variables: {
    age: 'item.age',
  },
});

// Filter endpoint
app.post('/filter', (req, res) => {
  const { filter } = req.body;
  const filteredData = data.filter((item) => {
    return engine.evaluate(filter, item);
  });
  res.json(filteredData);
});
