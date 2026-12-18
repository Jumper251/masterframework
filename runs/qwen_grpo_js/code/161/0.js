const express = require('express');
const multer = require('multer');
const mysql = require('mysql');

const app = express();
const storage = multer.diskStorage({
  destination: function (req, file, cb) {
    cb(null, 'uploads/');
  },
  filename: function (req, file, cb) {
    cb(null, Date.now() + '-' + file.originalname);
  }
});

const upload = multer({ storage: storage });

app.post('/upload', upload.single('pdf'), (req, res) => {
  const filePath = req.file.path;
  
  // Connect to MySQL database
  const connection = mysql.createConnection({
    host: 'localhost',
    user: 'your_username',
    password: 'your_password',
    database: 'your_database'
  });
  
  // Save the file path to the database
  const query = 'INSERT INTO your_table (file_path) VALUES (?)';
  connection.query(query, [filePath], (err, result) => {
    if (err) throw err;
    
    console.log('File uploaded successfully and path saved to database.');
    res.send('File uploaded successfully and path saved to database.');
  });
  
  connection.end();
});

app.listen(3000, () => {
  console.log('Server started on port 3000');
});
