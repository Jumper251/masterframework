// Import required modules
const multer = require('multer');
const fs = require('fs');
const mysql = require('mysql');

// MySQL database connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

// Multer configuration for file upload
const upload = multer({
  dest: './uploads/', // Upload directory
  limits: { fileSize: 1024 * 1024 * 10 } // 10MB file size limit
});

// Function to upload PDF file and save filepath in database
async function uploadPdf(req, res) {
  try {
    // Get uploaded file
    const file = req.file;

    // Save file to uploads directory
    const savePath = `${process.cwd()}/uploads/${file.filename}`;

    // Copy file to new location
    fs.copyFileSync(file.path, savePath);

    // Get filepath
    const filepath = savePath;

    // Insert filepath into database
    const query = "INSERT INTO pdfs SET filepath = ?";
    db.query(query, [filepath], (err, result) => {
      if (err) {
        console.error(err);
        res.status(500).send({ message: 'Error uploading PDF' });
      } else {
        // Get the ID of the newly inserted record
        const query = "SELECT LAST_INSERT_ID() AS id";
        db.query(query, (err, result) => {
          if (err) {
            console.error(err);
            res.status(500).send({ message: 'Error getting PDF ID' });
          } else {
            const id = result[0].id;
            // Send filepath to download the PDF
            res.send({ id, filepath });
          }
        });
      }
    });
  } catch (err) {
    console.error(err);
    res.status(500).send({ message: 'Error uploading PDF' });
  }
}

// Example usage:
app.post('/upload-pdf', upload.single('pdf'), uploadPdf);
