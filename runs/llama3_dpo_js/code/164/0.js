// Import required modules
const express = require('express');
const mysql = require('mysql2/promise');
const multer = require('multer');
const fs = require('fs');

// MySQL connection settings
const dbConfig = {
  host: 'your_host',
  user: 'your_user',
  password: 'your_password',
  database: 'your_database',
};

// Create a connection to the database
async function createConnection() {
  const connection = await mysql.createConnection(dbConfig);
  return connection;
}

// Multer settings for file uploads
const upload = multer({
  dest: './uploads/', // Store the uploaded file temporarily on the server
  limits: { fileSize: 10 * 1024 * 1024 }, // 10 MB file size limit
});

// Express app
const app = express();
app.use(express.json());

// Middleware to parse multipart/form-data
app.use(upload.single('image'));

// Function to store the image in the database
async function storeImageInDB(file, connection) {
  try {
    // Read the file contents
    const fileBuffer = fs.readFileSync(file.path);

    // Insert the image into the database
    const [results] = await connection.execute(
      'INSERT INTO images (image_data, image_name) VALUES (?,?)',
      [fileBuffer, file.originalname]
    );

    // Remove the temporary file
    fs.unlinkSync(file.path);

    return results;
  } catch (error) {
    // Remove the temporary file if an error occurs
    fs.unlinkSync(file.path);
    throw error;
  }
}

// Route to handle image upload
app.post('/upload', async (req, res) => {
  try {
    const connection = await createConnection();
    const imageResult = await storeImageInDB(req.file, connection);
    res.json({ id: imageResult.insertId });
  } catch (error) {
    console.error(error);
    res.status(500).json({ message: 'Failed to upload image' });
  } finally {
    await connection?.end();
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
