const express = require('express');
const fs = require('fs');
const path = require('path');

async function uploadFile(req, res) {
  // Check if the request has a file
  if (!req.files ||!req.files.file) {
    return res.status(400).json({ message: 'No file was provided' });
  }

  const file = req.files.file;
  const uploadDir = path.join(__dirname, 'uploads');

  // Create the uploads directory if it doesn't exist
  fs.promises.mkdir(uploadDir, { recursive: true })
   .catch((error) => {
      if (error.code === 'EEXIST') {
        // Directory already exists, no need to do anything
      } else {
        return res.status(500).json({ message: 'Failed to create uploads directory' });
      }
    });

  // Move the file to the uploads directory
  const filePath = path.join(uploadDir, file.originalname);
  try {
    await fs.promises.rename(file.path, filePath);
  } catch (error) {
    return res.status(500).json({ message: 'Failed to upload file' });
  }

  res.json({ message: 'File uploaded successfully' });
}
