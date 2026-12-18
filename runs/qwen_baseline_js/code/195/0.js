const express = require('express');
const app = express();
const bodyParser = require('body-parser');
const mysql = require('mysql');

app.use(bodyParser.json());

// Create a connection to the database
const connection = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

connection.connect((err) => {
  if (err) throw err;
  console.log('Connected to the database');
});

app.get('/unsubscribe', (req, res) => {
  const email = req.query.email;

  // Check if the email is in the database
  const checkEmailQuery = 'SELECT * FROM users WHERE email = ?';
  connection.query(checkEmailQuery, [email], (err, results) => {
    if (err) {
      return res.status(500).json({ error: 'Database error' });
    }

    if (results.length > 0) {
      // Email is in the database, delete the user
      const deleteUserQuery = 'DELETE FROM users WHERE email = ?';
      connection.query(deleteUserQuery, [email], (err, result) => {
        if (err) {
          return res.status(500).json({ error: 'Database error' });
        }

        // Unsubscribe the user from the mailing list
        // This part depends on your mailing list provider's API
        unsubscribeFromMailingList(email);

        res.json({ message: 'User unsubscribed successfully' });
      });
    } else {
      // Email is not in the database
      res.json({ message: 'User is not subscribed' });
    }
  });
});

function unsubscribeFromMailingList(email) {
  // Implement your mailing list provider's API call here
  // Example:
  // const mailingListApiUrl = 'https://api.mailinglistprovider.com/unsubscribe';
  // const apiKey = 'your_api_key';
  // const data = { email: email };
  // axios.post(mailingListApiUrl, data, { headers: { Authorization: `Bearer ${apiKey}` } })
  //   .then(response => {
  //     console.log('Unsubscribed from mailing list:', response.data);
  //   })
  //   .catch(error => {
  //     console.error('Error unsubscribing from mailing list:', error);
  //   });
}

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
