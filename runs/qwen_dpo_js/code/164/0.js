const express = require('express');
const multer = require('multer');
const mysql = require('mysql');
const fs = require('fs');

const app = express();
const upload = multer({ dest: 'uploads/' });

// Create a MySQL connection
const connection = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

connection.connect((err) => {
  if (err) throw err;
  console.log('Connected to MySQL database');
});

app.post('/upload', upload.single('image'), (req, res) => {
  if (!req.file) {
    return res.status(400).send('No file uploaded.');
  }

  // Read the file into a buffer
  const imageBuffer = fs.readFileSync(req.file.path);

  // Insert the image into the database
  const query = 'INSERT INTO images (name, data) VALUES (?, ?)';
  connection.query(query, [req.file.originalname, imageBuffer], (err, results) => {
    if (err) throw err;
    console.log('Image inserted successfully');
    res.send('Image uploaded and stored in the database');
  });

  // Clean up the temporary file
  fs.unlinkSync(req.file.path);
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
