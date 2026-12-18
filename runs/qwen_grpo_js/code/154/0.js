const fs = require('fs');
const path = require('path');
const { exec } = require('child_process');

// Define the source zip and destination directory
const sourceZip = '/path/to/archive.zip';
const destinationDir = '/tmp/unpack';

// Ensure the destination directory exists
if (!fs.existsSync(destinationDir)) {
  fs.mkdirSync(destinationDir, { recursive: true });
}

// Command to extract the zip file using tar
const command = `tar -xzf ${sourceZip} -C ${destinationDir}`;

// Execute the command
exec(command, (error, stdout, stderr) => {
  if (error) {
    console.error(`Error extracting files: ${stderr}`);
    return;
  }
  console.log(`Files extracted successfully to ${destinationDir}`);
});
