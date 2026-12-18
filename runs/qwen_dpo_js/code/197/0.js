document.getElementById('buyButton').addEventListener('click', function() {
    const stockName = document.getElementById('stockNameInput').value;
    const quantity = document.getElementById('quantityInput').value;

    // Assuming you have a function to insert data into the database
    insertIntoDatabase(stockName, quantity);

    buyFunction(stockName);
});

function buyFunction(stockName) {
    // Logic to handle the buy function using the stock name
    console.log(`Buying ${stockName}`);
}

function insertIntoDatabase(stockName, quantity) {
    // Database insertion logic here
    console.log(`Inserted ${quantity} of ${stockName} into the database`);
}
