const fs = require('fs');
const path = require('path');

// Create a string with some super secret info
const secretInfo = "This is a super secret message!";

// Define the file path
const filePath = path.join(__dirname, 'secret.txt');

// Write the super secret info to the file
fs.writeFile(filePath, secretInfo, (err) => {
    if (err) {
        console.error('Error writing to file:', err);
        return;
    }

    // Change the permissions of the file to read-only for the owner
    fs.chmod(filePath, 0o400, (err) => {
        if (err) {
            console.error('Error changing file permissions:', err);
            return;
        }

        // Print the name of the file to the console
        console.log('File created and permissions set:', filePath);
    });
});
