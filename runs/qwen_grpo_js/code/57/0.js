// Import necessary libraries
const express = require('express');
const multer = require('multer');
const sharp = require('sharp');

// Initialize Express app
const app = express();

// Set up storage engine for multer (to save uploaded files)
const storage = multer.memoryStorage();
const upload = multer({ storage });

// Route to handle image uploads
app.post('/upload', upload.single('image'), async (req, res) => {
  try {
    // Resize the image using sharp
    const resizedImageBuffer = await sharp(req.file.buffer)
      .resize(800, 600) // Example dimensions
      .toBuffer();

    // Send the resized image back as a response
    res.set('Content-Type', 'image/jpeg'); // Adjust content type based on your needs
    res.send(resizedImageBuffer);
  } catch (error) {
    // Handle errors gracefully
    res.status(500).send('Error processing image');
  }
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
