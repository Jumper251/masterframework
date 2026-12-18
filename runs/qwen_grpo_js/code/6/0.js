const fs = require('fs');
const path = require('path');

function listDirectoryContents(directoryPath) {
  return new Promise((resolve, reject) => {
    fs.readdir(directoryPath, (err, files) => {
      if (err) {
        reject(err);
      } else {
        resolve(files);
      }
    });
  });
}

// Example usage:
listDirectoryContents('/path/to/directory')
  .then(files => console.log(files))
  .catch(error => console.error(error));
