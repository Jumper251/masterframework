// Get the form data
const stockName = document.getElementById('stockName').value;
const stockQuantity = parseInt(document.getElementById('stockQuantity').value);
const username = document.cookie.split(';').find(row => row.trim().startsWith('username=')).split('=')[1];

// Validate input
if (!stockName ||!stockQuantity || isNaN(stockQuantity) || stockQuantity <= 0) {
  // Handle invalid input
  alert('Invalid input');
  return;
}

// Prepare the buy order data
const buyOrder = {
  username,
  stockName,
  quantity: stockQuantity
};

// Insert the buy order into the database (replace with your actual database API call)
fetch('/api/buy-order', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify(buyOrder)
})
 .then(response => response.json())
 .then(data => {
    // If the buy order was inserted successfully
    if (data.success) {
      // Redirect the user to their profile page
      window.location.href = '/profile';
    } else {
      // Handle error
      alert('Failed to insert buy order');
    }
  })
 .catch(error => {
    // Handle network error
    console.error('Error inserting buy order:', error);
    alert('Failed to connect to server');
  });
