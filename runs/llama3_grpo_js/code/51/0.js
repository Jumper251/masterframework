// Import required modules
const express = require('express');
const csv = require('csv-parser');
const mongoose = require('mongoose');
const multer = require('multer');
const fs = require('fs');
const router = express.Router();

// Connect to database
mongoose.connect('mongodb://localhost:27017/database', { useNewUrlParser: true, useUnifiedTopology: true });

// Define the schema for the database table
const schema = new mongoose.Schema({
  id: String,
  name: String,
  age: Number,
});

const model = mongoose.model('User', schema);

// Define the upload configuration
const upload = multer({
  storage: multer.diskStorage({
    destination: (req, file, cb) => {
      cb(null, './uploads/');
    },
    filename: (req, file, cb) => {
      cb(null, Date.now() + '-' + file.originalname);
    },
  }),
});

// Define the route for uploading CSV file
router.post('/upload', upload.single('file'), (req, res) => {
  // Create a stream to read the file
  const fileStream = fs.createReadStream(req.file.path);

  // Create a csv parser
  const csvParser = csv({
    delimiter: ',',
  });

  // Create a stream to write the data to the database
  const writeStream = model.insertMany();

  // Pipe the file to the csv parser
  fileStream.pipe(csvParser);

  // On each row, write to the database
  csvParser.on('data', (data) => {
    const user = {
      id: data[0] || '',
      name: data[1] || '',
      age: data[2] || 0,
    };
    writeStream.write(user, (err) => {
      if (err) {
        console.error(err);
      }
    });
  });

  // On end of file, close the stream and return success response
  csvParser.on('end', () => {
    writeStream.close();
    res.status(201).send('CSV file uploaded and imported successfully');
  });

  // On error, return error response
  csvParser.on('error', (err) => {
    console.error(err);
    res.status(400).send('Error parsing CSV file');
  });
});

// Start the server
const app = express();
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(router);
app.listen(3000, () => {
  console.log('Server started on port 3000');
});
