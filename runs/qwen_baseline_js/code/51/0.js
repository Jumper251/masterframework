const express = require('express');
const multer = require('multer');
const fs = require('fs');
const csv = require('csv-parser');
const sqlite3 = require('sqlite3').verbose();

const app = express();
const port = 3000;

// Setup storage for multer
const storage = multer.diskStorage({
  destination: function (req, file, cb) {
    cb(null, 'uploads/');
  },
  filename: function (req, file, cb) {
    cb(null, Date.now() + '-' + file.originalname);
  }
});

const upload = multer({ storage: storage });

// Connect to SQLite database
let db = new sqlite3.Database(':memory:', (err) => {
  if (err) {
    return console.error(err.message);
  }
  console.log('Connected to the in-memory SQlite database.');
});

// Create table
db.serialize(() => {
  db.run(`CREATE TABLE IF NOT EXISTS data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    column1 TEXT,
    column2 TEXT,
    column3 TEXT
  )`);
});

// Route to handle CSV upload
app.post('/upload-csv', upload.single('csvFile'), (req, res) => {
  if (!req.file) {
    return res.status(400).send('No file uploaded.');
  }

  const results = [];
  fs.createReadStream(req.file.path)
    .pipe(csv())
    .on('data', (row) => {
      results.push(row);
    })
    .on('end', () => {
      const stmt = db.prepare("INSERT INTO data (column1, column2, column3) VALUES (?, ?, ?)");
      results.forEach((row) => {
        stmt.run(row.column1, row.column2, row.column3);
      });
      stmt.finalize();

      res.send('CSV data imported successfully.');
    });
});

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}/`);
});
