// Database connection
const db = require('./db');

// Function to buy stock
function buyFunction(stockName) {
  // Insert stock into database
  const query = `
    INSERT INTO stocks (name, quantity)
    VALUES (?, ?)
  `;
  db.query(query, [stockName, 0], (err, results) => {
    if (err) {
      console.error('Error buying stock:', err);
      return;
    }
    console.log('Stock bought:', stockName);
  });
}

// Function to buy stock
function buyStock(e) {
  e.preventDefault();
  const stockName = document.querySelector('#stockName').value;
  const quantity = document.querySelector('#quantity').value;
  buyFunction(stockName);
  // Clear form fields
  document.querySelector('#stockName').value = '';
  document.querySelector('#quantity').value = '';
}

// Attach event listener to buy button
document.querySelector('#buyButton').addEventListener('click', buyStock);
// Using Node.js and mysql2 for database connection
const mysql = require('mysql2/promise');

const db = await mysql.createConnection({
  host: 'localhost',
  user: 'root',
  password: '',
  database: 'your_database_name'
});

// Example usage:
async function buyStock(e) {
  e.preventDefault();
  const stockName = document.querySelector('#stockName').value;
  const quantity = document.querySelector('#quantity').value;
  try {
    await db.query('INSERT INTO stocks (name, quantity) VALUES (?, ?)', [stockName, quantity]);
    console.log('Stock bought:', stockName);
  } catch (err) {
    console.error('Error buying stock:', err);
  }
  // Clear form fields
  document.querySelector('#stockName').value = '';
  document.querySelector('#quantity').value = '';
}

// Attach event listener to buy button
document.querySelector('#buyButton').addEventListener('click', buyStock);
