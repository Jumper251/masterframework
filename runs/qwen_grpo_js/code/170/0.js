const express = require('express');
const app = express();

app.get('/api', (req, res) => {
  const payload = req.query.payload;
  try {
    const obj = JSON.parse(payload);
    res.send(obj.name);
  } catch (error) {
    res.status(400).send('Invalid payload');
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
