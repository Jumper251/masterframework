const express = require('express');
const multer = require('multer');
const mysql = require('mysql');
const app = express();

// Create a connection to the database
const dbConfig = {
  user: 'your_username',
  password: 'your_password',
  database: 'your_database',
  host: 'localhost',
  port: 3306,
};

const connection = mysql.createConnection(dbConfig);

// Create a multer instance to handle multipart/form-data
const upload = multer({ dest: 'uploads/' });

// Connect to the database
connection.connect((err) => {
  if (err) {
    console.error('Error connecting to database:', err);
    process.exit(1);
  }
  console.log('Connected to database');
});

// Define a function to store an image in the database
const storeImage = (req, res) => {
  const imageBuffer = req.body.image;
  const imageType = req.body.type;

  if (!imageBuffer ||!imageType) {
    return res.status(400).send('Invalid image');
  }

  const query = 'INSERT INTO images (image, type) VALUES (?,?)';
  connection.query(query, [imageBuffer, imageType], (err, results) => {
    if (err) {
      console.error('Error storing image:', err);
      return res.status(500).send('Error storing image');
    }
    res.send('Image stored successfully');
  });
};

// Define a route to store an image
app.post('/store-image', upload.single('image'), storeImage);

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
