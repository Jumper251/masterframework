// Import required modules
const formidable = require('formidable');
const fs = require('fs');
const mysql = require('mysql');

// Database connection settings
const dbConfig = {
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
};

// Connect to the database
const db = mysql.createConnection(dbConfig);
db.connect((err) => {
  if (err) {
    console.error('error connecting:', err);
    return;
  }
  console.log('connected as id ' + db.threadId);
});

// Function to upload image
const uploadImage = (req, res) => {
  // Create a new form to handle multipart/form-data
  const form = new formidable.IncomingForm();

  // Set the upload directory
  form.uploadDir = './uploads';

  // Keep the uploaded file after uploading
  form.keepExtensions = true;

  // Parse the form data
  form.parse(req, (err, fields, files) => {
    if (err) {
      console.error('Error parsing form:', err);
      res.status(500).send({ message: 'Error parsing form' });
      return;
    }

    // Read the uploaded file
    const file = files.file;
    const filePath = file.path;
    const fileName = file.name;

    // Read the file and convert it to base64
    fs.readFile(filePath, (err, data) => {
      if (err) {
        console.error('Error reading file:', err);
        res.status(500).send({ message: 'Error reading file' });
        return;
      }

      // Convert the file to base64
      const base64String = data.toString('base64');

      // Insert the image name and base64 string into the database
      const query = 'INSERT INTO images (name, base64) VALUES (?, ?)';
      db.query(query, [fileName, base64String], (err, result) => {
        if (err) {
          console.error('Error inserting image:', err);
          res.status(500).send({ message: 'Error inserting image' });
          return;
        }

        // Remove the uploaded file
        fs.unlink(filePath, (err) => {
          if (err) {
            console.error('Error removing file:', err);
          }
        });

        res.send({ message: 'Image uploaded successfully' });
      });
    });
  });
};

// Export the uploadImage function
module.exports = uploadImage;
