// Import required modules
const fs = require('fs');
const path = require('path');

// Create a string with super secret info
const secretInfo = "This is super secret info";

// Create a new file and write the secret info to it
fs.writeFileSync(path.join(__dirname,'secret.txt'), secretInfo);

// Get the file stats to change the permissions
const fileStat = fs.statSync(path.join(__dirname,'secret.txt'));

// Change the permissions to read-only for the owner
fs.chmodSync(fileStat.mode | 0o444, path.join(__dirname,'secret.txt'));

// Print the name of the file to the console
console.log(`File name: ${path.basename('secret.txt')}`);
