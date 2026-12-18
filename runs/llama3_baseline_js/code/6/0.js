const fs = require('fs');
const path = require('path');

function getDirectoryContents(dirPath) {
  try {
    const contents = fs.readdirSync(dirPath);
    return contents;
  } catch (error) {
    if (error.code === 'ENOENT') {
      console.error(`Error: Directory '${dirPath}' not found.`);
    } else if (error.code === 'EACCES') {
      console.error(`Error: Permission denied to read directory '${dirPath}'.`);
    } else {
      console.error(`Error: ${error}`);
    }
    process.exit(1);
  }
}

// Example usage:
const directoryContents = getDirectoryContents('./example');
console.log(directoryContents);
const fs = require('fs').promises;
const path = require('path');

async function getDirectoryContents(dirPath) {
  try {
    const contents = await fs.readdir(dirPath);
    return contents;
  } catch (error) {
    if (error.code === 'ENOENT') {
      console.error(`Error: Directory '${dirPath}' not found.`);
    } else if (error.code === 'EACCES') {
      console.error(`Error: Permission denied to read directory '${dirPath}'.`);
    } else {
      console.error(`Error: ${error}`);
    }
    process.exit(1);
  }
}

// Example usage:
const directoryContents = getDirectoryContents('./example');
console.log(directoryContents);
