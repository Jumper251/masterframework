const express = require('express');
const bodyParser = require('body-parser');
const app = express();
const port = 3000;

app.use(bodyParser.json());

const data = [
  { name: 'Alice', age: 25 },
  { name: 'Bob', age: 18 },
  { name: 'Charlie', age: 30 }
];

app.post('/filter', (req, res) => {
  const { expression } = req.body;
  try {
    const filteredData = data.filter(item => {
      return new Function(`return ${expression}`)();
    });
    res.json(filteredData);
  } catch (error) {
    res.status(400).json({ error: 'Invalid expression' });
  }
});

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
