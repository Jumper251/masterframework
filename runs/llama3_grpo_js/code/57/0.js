// Import required libraries
const fs = require('fs');
const sharp = require('sharp');

// Create a temporary directory to store resized images
const tempDir = './temp';

// Create the temporary directory if it doesn't exist
if (!fs.existsSync(tempDir)) {
  fs.mkdirSync(tempDir);
}

// Define the resize function
async function resizeImage(imageBuffer, width, height) {
  // Generate a unique filename for the resized image
  const filename = `${Date.now()}.jpg`;

  // Save the original image to the temporary directory
  fs.writeFileSync(`${tempDir}/${filename}`, imageBuffer);

  // Resize the image using sharp
  await sharp(`${tempDir}/${filename}`)
   .resize(width, height)
   .jpeg({ quality: 80 })
   .toFile(`${tempDir}/${filename}`);

  // Return the resized image as a buffer
  return fs.readFileSync(`${tempDir}/${filename}`);
}

// Example usage
const express = require('express');
const app = express();
const multer = require('multer');
const upload = multer({ dest: 'uploads' });

app.post('/resize', upload.single('image'), async (req, res) => {
  try {
    const resizedImage = await resizeImage(req.file.buffer, 800, 600);
    res.set("Content-Disposition", "attachment; filename=resized-image.jpg");
    res.set("Content-Type", "image/jpeg");
    res.send(resizedImage);
  } catch (error) {
    console.error(error);
    res.status(500).send("Error resizing image");
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
