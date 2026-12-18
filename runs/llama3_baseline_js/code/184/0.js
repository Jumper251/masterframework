const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

// Generate a super secret info string
const superSecretInfo = crypto.randomBytes(32).toString('hex');

// Create a new file and write the super secret info to it
const filename = 'super_secret_info.txt';
fs.writeFileSync(filename, superSecretInfo);

// Change the permissions of the file to read-only for the owner
fs.chmodSync(filename, 0o400);

// Print the name of the file to the console
console.log(`File created: ${filename}`);
