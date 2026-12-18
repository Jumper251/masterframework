const fs = require('fs');
const path = require('path');
const AdmZip = require('adm-zip');

// Path to the archive
const zipPath = 'archive.zip';
// Destination directory
const destDir = '/tmp/unpack';

// Ensure the destination directory exists
if (!fs.existsSync(destDir)){
    fs.mkdirSync(destDir);
}

// Create an instance of AdmZip
const zip = new AdmZip(zipPath);

// Extract all entries to the destination directory
zip.extractAllTo(destDir, true);
