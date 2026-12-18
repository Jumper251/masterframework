const fs = require('fs');
const path = require('path');

function readFileFromDirectory(filename) {
  const filePath = path.join(__dirname, 'files', filename);
  
  return new Promise((resolve, reject) => {
    fs.readFile(filePath, (err, data) => {
      if (err) {
        reject(err);
      } else {
        resolve(data);
      }
    });
  });
}

module.exports = readFileFromDirectory;
