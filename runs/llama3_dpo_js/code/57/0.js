// Import dependencies
const multer = require('multer');
const sharp = require('sharp');
const fs = require('fs/promises');

// Set up multer for file uploads
const upload = multer({ dest: 'uploads/temp/' });

// Function to resize an image
async function resizeImage(file, width, height) {
  try {
    // Create a temporary file path
    const tempFilePath = `${upload.destination}/temp-${Date.now()}-${file.originalname}`;

    // Move the uploaded file to the temporary location
    await fs.rename(file.path, tempFilePath);

    // Resize the image
    const resizedImage = await sharp(tempFilePath)
     .resize(width, height, {
        fit: 'inside',
        withoutEnlargement: true,
      })
     .toFormat('jpeg', {
        quality: 80,
      });

    // Create a new file path for the resized image
    const resizedFilePath = `${upload.destination}/resized-${Date.now()}-${file.originalname}`;

    // Save the resized image
    await fs.rename(resizedImage.filename, resizedFilePath);

    // Remove the temporary file
    await fs.unlink(tempFilePath);

    // Return the resized image path
    return resizedFilePath;
  } catch (error) {
    // Remove the temporary file if there's an error
    await fs.unlink(`${upload.destination}/temp-${Date.now()}-${file.originalname}`);
    throw error;
  }
}

// Example usage
const express = require('express');
const app = express();

app.post('/resize', upload.single('image'), async (req, res) => {
  try {
    const resizedImagePath = await resizeImage(req.file, 800, 600);
    res.json({ resizedImagePath });
  } catch (error) {
    console.error(error);
    res.status(500).json({ error: 'Failed to resize image' });
  }
});
