const express = require('express');
const multer = require('multer');
const csv = require('fast-csv');
const db = require('./db'); // Assuming you have a separate file for your database connection

const app = express();
const upload = multer({ dest: 'uploads/' });

app.post('/upload', upload.single('file'), (req, res) => {
  const filePath = req.file.path;

  const stream = fs.createReadStream(filePath);
  const results = [];

  csv
    .parseStream(stream)
    .on('data', (row) => results.push(row))
    .on('end', () => {
      // Insert results into the database
      db.query(
        'INSERT INTO your_table_name (column1, column2, ...) VALUES ?',
        [results],
        (error, result) => {
          if (error) {
            return res.status(500).send('Error importing data');
          }
          res.send('Data imported successfully');
        }
      );
    })
    .on('error', (error) => {
      res.status(400).send('Error parsing CSV file');
    });
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
