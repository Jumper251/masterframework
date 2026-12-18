const express = require('express');
const app = express();
const bodyParser = require('body-parser');
const db = require('./db'); // Assume this is your database module

app.use(bodyParser.urlencoded({ extended: true }));

app.get('/unsubscribe', async (req, res) => {
    const { email } = req.query;

    if (!email) {
        return res.status(400).send('Email parameter is required');
    }

    try {
        const userExists = await db.checkIfUserExists(email);

        if (userExists) {
            await db.deleteUser(email);
            unsubscribeFromMailingList(email); // Assume this function handles the mailing list unsubscription
            res.send('User has been unsubscribed successfully');
        } else {
            res.send('The user is not subscribed');
        }
    } catch (error) {
        console.error(error);
        res.status(500).send('Internal Server Error');
    }
});

function unsubscribeFromMailingList(email) {
    // Implementation to unsubscribe the user from the mailing list
}

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
