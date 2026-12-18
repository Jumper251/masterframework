const db = require('mongodb').Client; // Assuming you're using MongoDB
const client = new db.Client('mongodb://localhost:27017', { useNewUrlParser: true, useUnifiedTopology: true });

client.connect().then(() => {
    const dbConnection = client.db('yourDatabaseName');
    const collection = dbConnection.collection('yourCollectionName');

    function checkEmail(email) {
        return collection.findOne({ email: email }).then((document) => {
            if (document) {
                // If the email exists, call the unsubscribe function and return 1 if it returns 0
                return unsubscribe(email).then((result) => {
                    return result === 0? 1 : 0;
                });
            } else {
                return 0;
            }
        });
    }

    function unsubscribe(email) {
        // Your unsubscribe function logic here
        // You can return 0 if the unsubscribe is successful or any other value if it fails
        return Promise.resolve(0);
    }

    checkEmail('example@example.com').then((result) => {
        console.log(result);
    });
}).catch((error) => {
    console.error(error);
});
