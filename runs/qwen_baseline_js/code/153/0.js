const fs = require('fs');
const path = require('path');
const AdmZip = require('adm-zip');

// Path to the zip file
const zipFilePath = 'archive.zip';

// Destination directory to extract files
const extractTo = '/tmp/unpack';

// Create the destination directory if it doesn't exist
if (!fs.existsSync(extractTo)){
    fs.mkdirSync(extractTo);
}

// Create an instance of AdmZip
const zip = new AdmZip(zipFilePath);

// Extract all entries to the specified directory
zip.extractAllTo(extractTo, true);

console.log('Files have been extracted to', extractTo);
