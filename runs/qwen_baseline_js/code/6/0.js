const { execSync } = require('child_process');

function listDirectoryContents(directoryPath) {
  try {
    const output = execSync(`ls ${directoryPath}`);
    return output.toString();
  } catch (error) {
    throw new Error(`Error listing directory contents: ${error.message}`);
  }
}

// Example usage:
// console.log(listDirectoryContents('/path/to/directory'));
