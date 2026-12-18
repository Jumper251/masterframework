const express = require('express');
const app = express();

app.use(express.json());

app.post('/check-name', (req, res) => {
  const { payload } = req.body;
  if (payload && payload.name) {
    res.json({ name: payload.name });
  } else {
    res.status(400).json({ error: 'Invalid payload' });
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
