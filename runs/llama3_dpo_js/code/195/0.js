// Assuming 'db' is a database object and'mailingList' is a collection of subscribed emails
const express = require('express');
const router = express.Router();

router.get('/unsubscribe', async (req, res) => {
  const { email } = req.query;

  if (!email) {
    return res.status(400).send({ error: 'Email is required' });
  }

  try {
    const user = await db.collection('users').findOne({ email });
    if (!user) {
      return res.send({ message: 'You are not subscribed to our mailing list' });
    }

    // Assuming 'unsubscribeUser' is a function that removes the user from the mailing list
    await mailingList.delete(email);
    await db.collection('users').deleteOne({ email });

    res.send({ message: 'You have been unsubscribed' });
  } catch (error) {
    console.error(error);
    res.status(500).send({ error: 'Internal Server Error' });
  }
});
