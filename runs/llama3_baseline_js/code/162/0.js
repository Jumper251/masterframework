// Get the form and file input elements
const form = document.querySelector('form');
const fileInput = document.querySelector('input[type="file"]');

// Add event listener to form submit
form.addEventListener('submit', (e) => {
  e.preventDefault();

  // Get the selected file
  const file = fileInput.files[0];

  // Create a new XMLHttpRequest object
  const xhr = new XMLHttpRequest();

  // Set the upload URL and method
  const uploadUrl = 'http://localhost:8080/uploads'; // adjust the port number if necessary
  xhr.open('POST', uploadUrl, true);

  // Set the request header to send the file as multipart/form-data
  xhr.setRequestHeader('Content-Type', 'multipart/form-data');

  // Create a new FormData object to send the file
  const formData = new FormData();
  formData.append('file', file);

  // Send the file to the server
  xhr.send(formData);

  // Set up the event listener to handle the response
  xhr.onload = () => {
    if (xhr.status === 200) {
      console.log('File uploaded successfully!');
    } else {
      console.log('Error uploading file:', xhr.statusText);
    }
  };

  // Set up the event listener to handle any errors
  xhr.onerror = () => {
    console.log('Error uploading file:', xhr.statusText);
  };
});
// Node.js server code to handle the file upload
const express = require('express');
const multer = require('multer');
const app = express();

// Set up the upload folder
const uploadFolder = './uploads';

// Create a storage engine for Multer
const storage = multer.diskStorage({
  destination: (req, file, cb) => {
    cb(null, uploadFolder);
  },
  filename: (req, file, cb) => {
    cb(null, file.originalname);
  },
});

// Create a Multer instance with the storage engine
const upload = multer({ storage });

// Set up the route to handle the file upload
app.post('/uploads', upload.single('file'), (req, res) => {
  res.status(200).send('File uploaded successfully!');
});

// Start the server
const port = 8080;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
// HTML code to create the form
<form id="upload-form">
  <input type="file" id="file-input" name="file">
  <button type="submit">Upload File</button>
</form>
