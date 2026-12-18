// Import required modules
const fs = require('fs');
const mysql = require('mysql');
const multer = require('multer');
const express = require('express');

// Set up MySQL connection
const db = mysql.createConnection({
    host: 'localhost',
    user: 'username',
    password: 'password',
    database: 'database_name'
});

// Connect to MySQL database
db.connect((err) => {
    if (err) {
        console.error('Error connecting to database:', err);
        return;
    }
    console.log('Connected to database');
});

// Set up Multer for file uploads
const upload = multer({ dest: './uploads/' });

// Express app setup
const app = express();
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Route to handle image uploads
app.post('/upload-image', upload.single('image'), (req, res) => {
    const imageBuffer = fs.readFileSync(req.file.path);
    const imageBase64 = imageBuffer.toString('base64');

    // Insert image into MySQL database
    const query = 'INSERT INTO images (image_data) VALUES (?)';
    db.query(query, [imageBase64], (err, results) => {
        if (err) {
            console.error('Error inserting image into database:', err);
            res.status(500).send({ message: 'Error uploading image' });
            return;
        }
        console.log('Image uploaded successfully');
        res.send({ message: 'Image uploaded successfully' });
    });
});

// Start Express server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
