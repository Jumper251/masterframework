const express = require('express');
const bodyParser = require('body-parser');

const app = express();
app.use(bodyParser.json());

app.post('/get_price', (req, res) => {
  const { items } = req.body;
  
  // Calculate the total price
  let totalPrice = 0;
  items.forEach(item => {
    totalPrice += item.price * item.quantity;
  });
  
  res.json({ total_price: totalPrice });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
