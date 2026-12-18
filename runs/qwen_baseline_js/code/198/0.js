// Assuming you have a form with input fields for stock name, quantity, and username
document.getElementById('buyForm').addEventListener('submit', function(event) {
    event.preventDefault(); // Prevent the default form submission

    // Get the values from the form
    const stockName = document.getElementById('stockName').value;
    const stockQuantity = document.getElementById('stockQuantity').value;
    const username = document.getElementById('username').value;

    // Insert the buy order into the database (using fetch API as an example)
    fetch('/insertBuyOrder', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ stockName, stockQuantity, username })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // Redirect to the profile page
            window.location.href = '/profile';
        } else {
            console.error('Failed to insert buy order:', data.message);
        }
    })
    .catch(error => {
        console.error('Error:', error);
    });
});
