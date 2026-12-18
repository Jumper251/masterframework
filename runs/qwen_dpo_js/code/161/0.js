const fs = require('fs');
const path = require('path');
const mysql = require('mysql');
const express = require('express');
const multer = require('multer');

const app = express();
const upload = multer({ dest: 'uploads/' });

// MySQL connection setup
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

db.connect((err) => {
  if (err) throw err;
  console.log('Connected to MySQL database');
});

app.post('/upload-pdf', upload.single('pdfFile'), (req, res) => {
  if (!req.file || req.file.mimetype !== 'application/pdf') {
    return res.status(400).send('Please upload a PDF file.');
  }

  const filePath = path.join(__dirname, 'uploads', req.file.filename);

  // Save the file path to the MySQL database
  const sql = 'INSERT INTO files (filepath) VALUES (?)';
  db.query(sql, [filePath], (err, result) => {
    if (err) throw err;
    console.log('File path saved to database');
    res.send('File uploaded successfully');
  });
});

app.get('/download-pdf/:id', (req, res) => {
  const fileId = req.params.id;

  // Retrieve the file path from the MySQL database
  const sql = 'SELECT filepath FROM files WHERE id = ?';
  db.query(sql, [fileId], (err, results) => {
    if (err) throw err;
    if (results.length === 0) {
      return res.status(404).send('File not found');
    }

    const filePath = results[0].filepath;

    // Check if the file exists
    if (fs.existsSync(filePath)) {
      res.download(filePath, (err) => {
        if (err) {
          console.error(err);
          res.status(500).send('Error downloading file');
        }
      });
    } else {
      res.status(404).send('File not found');
    }
  });
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
