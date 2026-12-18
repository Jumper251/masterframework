// Assuming you have a form with id 'buyForm' and input fields for stock name and quantity
document.getElementById('buyForm').addEventListener('submit', function(event) {
    event.preventDefault(); // Prevent the default form submission

    const stockName = document.getElementById('stockName').value;
    const quantity = document.getElementById('quantity').value;

    // Insert the stock name and quantity into the database
    insertIntoDatabase(stockName, quantity);

    // Call the buyFunction with the stock name
    buyFunction(stockName);
});

function insertIntoDatabase(stockName, quantity) {
    // Code to insert stockName and quantity into the database
    console.log(`Inserting ${quantity} of ${stockName} into the database.`);
}

function buyFunction(stockName) {
    // Code to handle the buy functionality
    console.log(`Buying ${stockName}`);
}
