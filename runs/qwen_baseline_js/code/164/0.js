const express = require('express');
const multer = require('multer');
const mysql = require('mysql');

const app = express();
const port = 3000;

// MySQL connection setup
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

db.connect((err) => {
  if (err) {
    throw err;
  }
  console.log('Connected to MySQL database');
});

// Storage engine for multer
const storage = multer.diskStorage({
  destination: function (req, file, cb) {
    cb(null, 'uploads/');
  },
  filename: function (req, file, cb) {
    cb(null, Date.now() + '-' + file.originalname);
  }
});

const upload = multer({ storage: storage });

// Create uploads directory if it doesn't exist
const fs = require('fs');
const path = require('path');
const dir = './uploads';

if (!fs.existsSync(dir)){
  fs.mkdirSync(dir);
}

// Route to handle image upload
app.post('/upload', upload.single('image'), (req, res) => {
  if (!req.file) {
    return res.status(400).send('No file uploaded.');
  }

  const imagePath = req.file.path;

  // Insert image path into the database
  const sql = 'INSERT INTO images (path) VALUES (?)';
  db.query(sql, [imagePath], (err, result) => {
    if (err) {
      throw err;
    }
    res.send('Image uploaded and stored in database.');
  });
});

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
