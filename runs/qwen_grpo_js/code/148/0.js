const express = require('express');
const app = express();

app.get('/info', (req, res) => {
  const userInfo = {
    username: 'john_doe',
    email: 'john@example.com',
    ssnLastFour: '1234'
  };

  // Ensure the SSN is not exposed in production
  if (process.env.NODE_ENV === 'production') {
    delete userInfo.ssnLastFour;
  }

  res.send(userInfo);
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
