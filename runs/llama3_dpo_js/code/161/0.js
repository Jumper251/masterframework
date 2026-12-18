// Import required modules
const fs = require('fs');
const path = require('path');
const mysql = require('mysql');
const express = require('express');
const { v4: uuidv4 } = require('uuid');
const multer = require('multer');

// Set up multer to handle file uploads
const upload = multer({ dest: 'uploads/' });

// Set up database connection
const db = mysql.createConnection({
  host: 'your_host',
  user: 'your_user',
  password: 'your_password',
  database: 'your_database'
});

// Function to upload a PDF file
async function uploadPdf(req, res) {
  try {
    // Get the uploaded file
    const file = req.file;

    // Generate a unique filename
    const filename = `${uuidv4()}.pdf`;

    // Move the file to its final destination
    const filePath = path.join('uploads', filename);
    await fs.promises.rename(file.path, filePath);

    // Insert the filepath into the database
    const query = 'INSERT INTO your_table (filepath) VALUES?';
    const values = [filePath];
    await db.query(query, [values], (err, results) => {
      if (err) {
        // Handle database error
        console.error(err);
        res.status(500).send({ message: 'Failed to upload file' });
      } else {
        // Get the filepath from the database
        const query = 'SELECT filepath FROM your_table ORDER BY id DESC LIMIT 1';
        db.query(query, (err, results) => {
          if (err) {
            // Handle database error
            console.error(err);
            res.status(500).send({ message: 'Failed to retrieve file path' });
          } else {
            // Send the filepath to the client for download
            res.json({ filepath: results[0].filepath });
          }
        });
      }
    });
  } catch (err) {
    // Handle file upload error
    console.error(err);
    res.status(500).send({ message: 'Failed to upload file' });
  }
}

// Example usage:
express.app.post('/upload', upload.single('file'), uploadPdf);
