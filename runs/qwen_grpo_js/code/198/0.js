// Get the input values from the form
const stockName = document.getElementById('stock-name').value;
const stockQuantity = parseInt(document.getElementById('stock-quantity').value);
const username = document.getElementById('username').value;

// Prepare the data object to be sent to the server
const data = {
    username: username,
    stockName: stockName,
    stockQuantity: stockQuantity
};

// Send the data to the server using fetch API
fetch('/buy-order', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(data)
})
.then(response => response.json())
.then(data => {
    // Redirect the user to the profile page
    window.location.href = '/profile';
})
.catch(error => {
    console.error('Error placing buy order:', error);
});
