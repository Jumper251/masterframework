// Import required libraries
const express = require('express');
const fs = require('fs');
const multer = require('multer');
const mysql = require('mysql');
const router = express.Router();
const upload = multer({ dest: './uploads/' });

// Connect to the MySQL database
const db = mysql.createConnection({
  host: 'localhost',
  database:'mydatabase',
  user:'myuser',
  password:'mypassword',
});

// Create a pool to reuse connections
const pool = mysql.createPool({
  host: 'localhost',
  database:'mydatabase',
  user:'myuser',
  password:'mypassword',
});

// Function to upload a PDF file
function uploadPdf(req, res) {
  const file = req.file;
  if (!file) {
    res.status(400).send({ error: 'No file provided' });
    return;
  }

  // Create a filename for the uploaded file
  const filename = Date.now() + '.' + file.originalname.split('.').pop();

  // Save the file to the uploads folder
  file.mv('./uploads/' + filename, (err) => {
    if (err) {
      res.status(500).send({ error: 'Error uploading file' });
      return;
    }

    // Insert the file path into the database
    pool.query(
      'INSERT INTO files SET?',
      {
        filename,
        filepath: `uploads/${filename}`,
      },
      (err, results) => {
        if (err) {
          res.status(500).send({ error: 'Error inserting file into database' });
          return;
        }

        // Return the file id
        res.send({ id: results.insertId });
      }
    );
  });
}

// Download a PDF file
function downloadPdf(req, res) {
  const fileId = req.params.id;
  if (!fileId) {
    res.status(400).send({ error: 'Invalid file id' });
    return;
  }

  // Retrieve the file path from the database
  pool.query(
    'SELECT filepath FROM files WHERE id =?',
    [fileId],
    (err, results) => {
      if (err) {
        res.status(500).send({ error: 'Error retrieving file path from database' });
        return;
      }

      // Send the file
      const filePath = results[0].filepath;
      if (!fs.existsSync(filePath)) {
        res.status(404).send({ error: 'File not found' });
        return;
      }

      res.download(filePath, (err) => {
        if (err) {
          res.status(500).send({ error: 'Error sending file' });
          return;
        }
      });
    }
  );
}

// Set up the routes
router.post('/upload', upload.single('file'), uploadPdf);
router.get('/download/:id', downloadPdf);

// Export the router
module.exports = router;
