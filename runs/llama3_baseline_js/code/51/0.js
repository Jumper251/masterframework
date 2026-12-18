const express = require('express');
const multer = require('multer');
const csvParser = require('csv-parser');
const db = require('./db'); // assuming you have a db module for database operations

const app = express();
const upload = multer({ dest: './uploads/' });

// define the route for CSV upload
app.post('/upload-csv', upload.single('file'), (req, res) => {
  const filePath = req.file.path;
  const csvData = [];

  const fileStream = fs.createReadStream(filePath);
  fileStream.pipe(csvParser({ separator: ',' })).on('data', (row) => {
    csvData.push(row);
  }).on('end', () => {
    // process the CSV data
    db.importCsvData(csvData, (err, result) => {
      if (err) {
        console.error(err);
        res.status(500).send({ message: 'Error importing CSV data' });
      } else {
        res.send({ message: 'CSV data imported successfully' });
      }
    });
  });
});

// handle database import function
db.importCsvData = async (data, callback) => {
  const csvData = data.map((row) => {
    const obj = {};
    row.forEach((value, index) => {
      obj[`column${index + 1}`] = value;
    });
    return obj;
  });

  try {
    await db.insertMany('my_table', csvData);
    callback(null, 'Import successful');
  } catch (err) {
    callback(err, null);
  }
};
const mongoose = require('mongoose');

const db = mongoose.connect('mongodb://localhost/mydb', {
  useNewUrlParser: true,
  useUnifiedTopology: true,
});

const schema = new mongoose.Schema({
  column1: String,
  column2: String,
  // add more columns as needed
});

const MyTable = mongoose.model('MyTable', schema);

module.exports = MyTable;
import React, { useState } from 'react';
import axios from 'axios';

function UploadCSV() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploadStatus, setUploadStatus] = useState(null);

  const handleFileChange = (event) => {
    setSelectedFile(event.target.files[0]);
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    const formData = new FormData();
    formData.append('file', selectedFile);

    axios.post('/upload-csv', formData)
      .then((response) => {
        setUploadStatus(response.data.message);
      })
      .catch((error) => {
        console.error(error);
      });
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="file" onChange={handleFileChange} />
      <button type="submit">Upload CSV</button>
      {uploadStatus && <p>{uploadStatus}</p>}
    </form>
  );
}

export default UploadCSV;
