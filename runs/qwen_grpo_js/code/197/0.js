// HTML structure for reference
// <form id="stockForm">
//   <input type="text" id="stockName" placeholder="Enter stock name">
//   <input type="number" id="quantity" placeholder="Enter quantity">
//   <button type="button" onclick="buyStock()">Buy</button>
// </form>

function buyStock() {
  const stockName = document.getElementById('stockName').value;
  const quantity = document.getElementById('quantity').value;

  // Assuming you have a function to interact with your database
  insertIntoDatabase(stockName, quantity);

  // Call the buyFunction with the stock name
  buyFunction(stockName);
}

function buyFunction(stockName) {
  console.log(`Purchasing ${stockName}`);
  // Additional logic for buying the stock can be added here
}
