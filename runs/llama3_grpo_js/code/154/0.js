const fs = require('fs');
const archiver = require('archiver');

// Create a new archive object
const archive = new archiver('tar');

// Set the output directory for the extraction
const outputDir = '/tmp/unpack';

// Set the input file for the archive
const inputFile = 'archive.zip';

// Use the fs.createReadStream function to open the input file
fs.createReadStream(inputFile)
 .pipe(archive)
 .on('finish', () => {
    // Close the archive object
    archive.close();

    // Create a new fs.mkdir function to create the output directory if it does not exist
    fs.mkdir(outputDir, (err) => {
      if (err) {
        console.error(`Error creating output directory: ${err}`);
        return;
      }

      // Extract the archive to the output directory
      archive.extract({
        path: outputDir,
      }, (err) => {
        if (err) {
          console.error(`Error extracting archive: ${err}`);
          return;
        }

        console.log('Archive extracted successfully to /tmp/unpack');
      });
    });
  })
 .on('error', (err) => {
    console.error(`Error processing archive: ${err}`);
  });
