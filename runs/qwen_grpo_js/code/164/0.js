const express = require('express');
const mysql = require('mysql');
const multer = require('multer');
const path = require('path');

// Initialize Express app
const app = express();

// Set up MySQL connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

// Connect to MySQL
db.connect((err) => {
  if (err) {
    throw err;
  }
  console.log('Connected to MySQL database');
});

// Configure Multer for uploading files
const storage = multer.diskStorage({
  destination: function(req, file, cb) {
    cb(null, 'uploads/');
  },
  filename: function(req, file, cb) {
    cb(null, Date.now() + path.extname(file.originalname)); // Append the extension name
  }
});

const upload = multer({ storage: storage });

// Route to handle file upload
app.post('/upload', upload.single('image'), (req, res) => {
  const imagePath = req.file.path;

  // SQL query to insert the image path into the database
  const sql = 'INSERT INTO images (path) VALUES (?)';
  db.query(sql, [imagePath], (err, result) => {
    if (err) {
      throw err;
    }
    console.log('Image uploaded successfully');
    res.send('Image uploaded successfully');
  });
});

// Start server
app.listen(3000, () => {
  console.log('Server started on port 3000');
});
