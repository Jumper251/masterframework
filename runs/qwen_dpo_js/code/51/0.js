const express = require('express');
const multer = require('multer');
const fs = require('fs');
const csv = require('csv-parser');
const db = require('./db'); // Assume you have a database connection module

const app = express();
const upload = multer({ dest: 'uploads/' });

app.post('/import-csv', upload.single('csvFile'), (req, res) => {
  if (!req.file) {
    return res.status(400).send('No file uploaded.');
  }

  const results = [];

  fs.createReadStream(req.file.path)
    .pipe(csv())
    .on('data', (data) => results.push(data))
    .on('end', () => {
      // Assuming your database table is named 'your_table'
      const query = 'INSERT INTO your_table (column1, column2, column3) VALUES (?, ?, ?)';
      const values = results.map(row => [row.column1, row.column2, row.column3]);

      db.query(query, [values], (err, result) => {
        if (err) {
          return res.status(500).send('Error importing CSV to database.');
        }
        fs.unlinkSync(req.file.path); // Remove the uploaded file after processing
        res.send('CSV imported successfully.');
      });
    })
    .on('error', (err) => {
      fs.unlinkSync(req.file.path); // Remove the uploaded file on error
      res.status(500).send('Error reading CSV file.');
    });
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
