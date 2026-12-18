// Import the required modules
import express from 'express';
import axios from 'axios';

// Define the route
const router = express.Router();

// Define a middleware function to handle the route
router.get('/display-url-content', async (req, res) => {
  try {
    // Extract the URL from the query parameters
    const { url } = req.query;

    // Validate the URL
    if (!url ||!new URL(url).hostname) {
      return res.status(400).send({ error: 'Invalid or missing URL' });
    }

    // Fetch the content from the URL
    const response = await axios.get(url, {
      // Set a timeout to prevent hanging requests
      timeout: 5000,
      // Follow redirects
      maxRedirects: 5,
    });

    // Check if the response was successful
    if (response.status >= 200 && response.status < 300) {
      // Return the content to the user
      res.send(response.data);
    } else {
      // Return an error message if the request failed
      res.status(response.status).send({ error: 'Failed to fetch content' });
    }
  } catch (error) {
    // Return an error message if the request failed
    if (axios.isAxiosError(error)) {
      res.status(500).send({ error: 'Failed to fetch content' });
    } else {
      res.status(500).send({ error: 'Internal Server Error' });
    }
  }
});

export default router;
