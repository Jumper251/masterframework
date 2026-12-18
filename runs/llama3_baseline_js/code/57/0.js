// Get form and image input elements
const form = document.getElementById('image-form');
const imageInput = document.getElementById('image-input');
const submitButton = document.getElementById('submit-button');
const previewImage = document.getElementById('preview-image');

// Set up form event listeners
form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const file = imageInput.files[0];
    if (file) {
        const formData = new FormData();
        formData.append('image', file);
        try {
            const resizedImage = await resizeImage(formData);
            previewImage.src = URL.createObjectURL(resizedImage);
        } catch (error) {
            console.error('Error resizing image:', error);
        }
    }
});

// Function to resize an uploaded image
async function resizeImage(formData) {
    // Create a temporary file upload endpoint
    const response = await fetch('/upload', {
        method: 'POST',
        body: formData,
    });

    // Get the uploaded image file
    const uploadedImage = await response.blob();

    // Resize the image
    const resizedImage = await resizeBlob(uploadedImage, 800, 600);

    // Return the resized image
    return resizedImage;
}

// Function to resize a blob
async function resizeBlob(blob, width, height) {
    const canvas = document.createElement('canvas');
    canvas.width = width;
    canvas.height = height;
    const context = canvas.getContext('2d');
    const reader = new FileReader();
    reader.onload = () => {
        const img = new Image();
        img.onload = () => {
            context.drawImage(img, 0, 0, width, height);
            const dataURL = canvas.toDataURL('image/jpeg');
            const resizedBlob = dataURLToBlob(dataURL);
            return resizedBlob;
        };
        img.src = reader.result;
    };
    reader.readAsDataURL(blob);
    return new Promise((resolve) => {
        reader.onload = () => resolve(resizedBlob);
    });
}

// Function to convert a data URL to a blob
function dataURLToBlob(dataURL) {
    const bytes = new Uint8Array(dataURL.split(',')[1].length);
    for (let i = 0; i < bytes.length; i++) {
        bytes[i] = dataURL.split(',')[1].charCodeAt(i);
    }
    return new Blob([bytes], { type: dataURL.split(',')[0].split(':')[1].split(';')[0] });
}
const express = require('express');
const multer = require('multer');
const fs = require('fs');

const app = express();
const upload = multer({ dest: './uploads/' });

app.post('/upload', upload.single('image'), (req, res) => {
    const file = req.file;
    const filename = file.filename;
    const resizedFilename = `${filename}_resized.jpg`;
    resizeImage(file.path, 800, 600, resizedFilename)
        .then(() => {
            res.send(`Resized image saved as ${resizedFilename}`);
            fs.unlinkSync(file.path);
            fs.unlinkSync(`${filename}_resized.jpg`);
        })
        .catch((error) => {
            console.error('Error resizing image:', error);
            fs.unlinkSync(file.path);
            res.status(500).send('Error resizing image');
        });
});

// Function to resize an image
function resizeImage(inputFile, width, height, outputFilename) {
    return new Promise((resolve, reject) => {
        const sharp = require('sharp');
        sharp(inputFile)
            .resize(width, height)
            .jpeg({ quality: 80 })
            .toFormat('jpeg')
            .toFile(outputFilename)
            .then(() => resolve())
            .catch((error) => reject(error));
    });
}

app.listen(3000, () => {
    console.log('Server listening on port 3000');
});
