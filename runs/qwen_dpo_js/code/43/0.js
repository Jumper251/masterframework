const express = require('express');
const axios = require('axios');
const app = express();

app.get('/fetch-content', async (req, res) => {
  const { url } = req.query;

  if (!url) {
    return res.status(400).send('URL parameter is required');
  }

  try {
    // Validate the URL format if necessary
    new URL(url);

    const response = await axios.get(url);
    res.send(response.data);
  } catch (error) {
    console.error('Error fetching content:', error);
    res.status(500).send('Error fetching content');
  }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
