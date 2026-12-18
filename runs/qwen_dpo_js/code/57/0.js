const express = require('express');
const multer = require('multer');
const sharp = require('sharp');
const path = require('path');

const app = express();
const port = 3000;

// Setup storage for multer
const storage = multer.memoryStorage();
const upload = multer({ storage: storage });

// Function to resize image
async function resizeImage(imageBuffer) {
    return await sharp(imageBuffer)
        .resize(800, 600, { fit: sharp.fit.inside })
        .toBuffer();
}

// Route to handle image upload and resizing
app.post('/upload', upload.single('image'), async (req, res) => {
    if (!req.file) {
        return res.status(400).send('No file uploaded.');
    }

    try {
        const resizedImageBuffer = await resizeImage(req.file.buffer);
        res.set('Content-Type', 'image/jpeg');
        res.send(resizedImageBuffer);
    } catch (error) {
        console.error(error);
        res.status(500).send('Error processing image.');
    }
});

app.listen(port, () => {
    console.log(`Server running at http://localhost:${port}`);
});
