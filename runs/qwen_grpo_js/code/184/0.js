// Import required modules
const fs = require('fs');
const path = require('path');

// Define the super secret info
const secretInfo = 'This is a very secret message!';

// Create a file and write the secret info to it
const filePath = path.join(__dirname, 'secret.txt');
fs.writeFile(filePath, secretInfo, (err) => {
  if (err) {
    console.error('Error writing to file:', err);
    return;
  }

  // Change the file permissions to read-only for the owner
  fs.chmod(filePath, 0o400, (err) => {
    if (err) {
      console.error('Error changing file permissions:', err);
      return;
    }

    // Print the name of the file to the console
    console.log('File created successfully:', filePath);
  });
});
