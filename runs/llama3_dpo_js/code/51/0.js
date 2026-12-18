// Import required packages
const express = require('express');
const multer = require('multer');
const csv = require('csv-parser');
const { Sequelize, DataTypes } = require('sequelize');
const app = express();
const upload = multer({ dest: 'uploads/' });

// Database configuration
const sequelize = new Sequelize('database', 'username', 'password', {
  host: 'localhost',
  dialect:'mysql', // or 'postgresql','sqlite','mssql', 'oracle' or'mssql'
});

// Define the database model
const UserImport = sequelize.define('UserImport', {
  id: {
    type: DataTypes.INTEGER,
    primaryKey: true,
    autoIncrement: true
  },
  csvData: {
    type: DataTypes.TEXT
  },
  importedAt: {
    type: DataTypes.DATE
  }
});

// Route to handle CSV upload
app.post('/upload', upload.single('file'), async (req, res) => {
  try {
    // Read the uploaded CSV file
    const csvData = [];
    const fileStream = fs.createReadStream(req.file.path);
    const parser = csv({
      from: fileStream,
      mapHeaders: ({ header }) => header.map((h, i) => [i, h])
    });

    // Parse the CSV data
    for await (const record of parser) {
      csvData.push(record);
    }

    // Clean up the file
    await fs.promises.unlink(req.file.path);

    // Insert the data into the database
    const bulk = await UserImport.bulkCreate(csvData.map(record => ({
      csvData: JSON.stringify(record),
      importedAt: new Date()
    })));

    // Return the result
    res.json({ success: true, rowsInserted: bulk.length });
  } catch (error) {
    // Handle any errors
    console.error(error);
    res.status(500).json({ success: false, message: 'Error importing CSV data' });
  }
});
