// Import required libraries
const express = require('express');
const mysql = require('mysql');
const app = express();

// Create a connection to the database
const db = mysql.createConnection({
    host: 'localhost',
    database:'stock_database',
    user: 'username',
    password: 'password'
});

// Connect to the database
db.connect((err) => {
    if (err) {
        console.error(err);
        return;
    }
    console.log('Connected to the database');
});

// Function to buy stock
function buyStock(req, res) {
    const stockName = req.body.stockName;
    const quantity = req.body.quantity;

    // Validate input
    if (!stockName ||!quantity) {
        res.status(400).send('Invalid stock name or quantity');
        return;
    }

    db.query('INSERT INTO stocks (stock_name, quantity) VALUES (?,?)', [stockName, quantity], (err, results) => {
        if (err) {
            console.error(err);
            res.status(500).send('Error inserting stock into database');
            return;
        }
        res.send(`Stock ${stockName} bought successfully!`);
    });
}

// Function to buy a stock
function buyFunction(stockName) {
    // Validate input
    if (!stockName) {
        console.error('Invalid stock name');
        return;
    }

    // Insert stock into the database
    db.query('INSERT INTO stocks (stock_name, quantity) VALUES (?,?)', [stockName, 1], (err, results) => {
        if (err) {
            console.error(err);
            return;
        }
        console.log(`Stock ${stockName} bought successfully!`);
    });
}

// Route to handle buy button click
app.post('/buy', (req, res) => {
    buyStock(req, res);
});

// Start the server
app.listen(3000, () => {
    console.log('Server started on port 3000');
});
