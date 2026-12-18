const express = require('express');
const multer = require('multer');
const mysql = require('mysql');
const path = require('path');

const app = express();
const port = 3000;

// Set up storage engine
const storage = multer.diskStorage({
  destination: function (req, file, cb) {
    cb(null, 'uploads/');
  },
  filename: function (req, file, cb) {
    cb(null, Date.now() + path.extname(file.originalname)); // Append timestamp to filename to avoid conflicts
  }
});

const upload = multer({ storage });

// Database connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'yourusername',
  password: 'yourpassword',
  database: 'yourdatabase'
});

db.connect((err) => {
  if (err) {
    throw err;
  }
  console.log('MySQL Connected...');
});

// Upload PDF route
app.post('/upload-pdf', upload.single('pdf'), (req, res) => {
  const filePath = `uploads/${req.file.filename}`;

  // Save file path to database
  const sql = 'INSERT INTO files (file_path) VALUES (?)';
  db.query(sql, [filePath], (err, result) => {
    if (err) {
      throw err;
    }
    res.send('File uploaded and path saved to database');
  });
});

// Download PDF route
app.get('/download-pdf/:id', (req, res) => {
  const fileId = req.params.id;

  // Retrieve file path from database
  const sql = 'SELECT file_path FROM files WHERE id = ?';
  db.query(sql, [fileId], (err, results) => {
    if (err) {
      throw err;
    }

    if (results.length > 0) {
      const filePath = results[0].file_path;
      res.download(filePath);
    } else {
      res.status(404).send('File not found');
    }
  });
});

app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
