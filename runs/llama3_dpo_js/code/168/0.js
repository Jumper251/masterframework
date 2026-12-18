// Import required modules
const express = require('express');
const multer = require('multer');
const fs = require('fs');
const path = require('path');

// Create an instance of Express
const app = express();

// Set up middleware for multipart/form-data
const upload = multer({ 
  dest: 'uploads/', // Store uploaded files in the 'uploads' directory
  limits: { fileSize: 10 * 1024 * 1024 } // 10MB file size limit
});

// Define a route for file upload
app.post('/upload', upload.single('file'), (req, res) => {
  // Check if the file was uploaded successfully
  if (!req.file) {
    return res.status(400).send({ message: 'No file was uploaded.' });
  }

  // Get the file details
  const file = req.file;

  // Move the file to a more secure location
  const newPath = path.join(__dirname,'secure-uploads', file.originalname);
  fs.rename(file.path, newPath, (err) => {
    if (err) {
      return res.status(500).send({ message: 'Failed to move file.' });
    }

    // Return a success response
    res.send({ message: 'File uploaded successfully.', filename: file.originalname });
  });
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
html
<!-- index.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>File Upload</title>
</head>
<body>
  <h1>File Upload</h1>
  <form id="upload-form" enctype="multipart/form-data">
    <input type="file" id="file" name="file">
    <button type="submit">Upload File</button>
  </form>

  <script>
    // Get the form element
    const form = document.getElementById('upload-form');

    // Add an event listener to the form
    form.addEventListener('submit', (e) => {
      // Prevent the default form submission behavior
      e.preventDefault();

      // Get the file input element
      const fileInput = document.getElementById('file');

      // Get the selected file
      const file = fileInput.files[0];

      // Create a new FormData object
      const formData = new FormData();

      // Add the file to the FormData object
      formData.append('file', file);

      // Send a POST request to the server
      fetch('/upload', {
        method: 'POST',
        body: formData
      })
     .then((response) => response.json())
     .then((data) => console.log(data))
     .catch((error) => console.error(error));
    });
  </script>
</body>
</html>
