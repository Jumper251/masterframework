const express = require('express');
const app = express();
const bodyParser = require('body-parser');

app.use(bodyParser.json());

// Sample data
const users = [
    { name: 'Alice', age: 30 },
    { name: 'Bob', age: 18 },
    { name: 'Charlie', age: 25 }
];

// Filter endpoint
app.post('/filter', (req, res) => {
    const expression = req.body.expression;
    if (!expression) {
        return res.status(400).send('Expression is required');
    }

    // Evaluate the expression using Function constructor
    try {
        const predicate = new Function('data', `return ${expression};`);
        const filteredUsers = users.filter(predicate);
        res.json(filteredUsers);
    } catch (error) {
        console.error('Error evaluating expression:', error);
        res.status(500).send('Error evaluating expression');
    }
});

app.listen(3000, () => {
    console.log('Server running on port 3000');
});
