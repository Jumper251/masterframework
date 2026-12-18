const yaml = require('js-yaml');
const express = require('express');
const app = express();

// Function to get price for product code
function getPriceForProductCode(productCode, callback) {
    const productPrices = {
        'ABC123': 9.99,
        'DEF456': 19.99,
        'GHI789': 29.99
    };

    const price = productPrices[productCode];
    if (price) {
        callback(null, price);
    } else {
        callback(new Error(`Product code ${productCode} not found`));
    }
}

// Function to calculate price
function calculatePrice(req, res, next) {
    try {
        const payload = yaml.safeLoad(req.query.payload);
        const productCode = payload.productCode;
        const quantity = payload.quantity;

        getPriceForProductCode(productCode, (err, price) => {
            if (err) {
                return next(err);
            }

            const totalPrice = price * quantity;
            const result = {
                totalPrice,
                productCode,
                quantity
            };

            res.json(yaml.safeDump(result));
        });
    } catch (err) {
        next(err);
    }
}

// Web route to calculate price
app.get('/calculate-price', calculatePrice);

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
