const express = require('express');
const app = express();
const port = 3000;

app.get('/api', (req, res) => {
  const payload = req.query.payload;
  
  try {
    const payloadObject = JSON.parse(payload);
    const name = payloadObject.name;
    res.send(name);
  } catch (error) {
    res.status(400).send('Invalid JSON payload');
  }
});

app.listen(port, () => {
  console.log(`App listening at http://localhost:${port}`);
});
