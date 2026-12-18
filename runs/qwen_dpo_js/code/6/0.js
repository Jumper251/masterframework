const { execSync } = require('child_process');

function listDirectoryContents(directoryPath) {
  try {
    // Use execSync to run the 'ls' command in the specified directory
    const output = execSync(`ls "${directoryPath}"`);
    // Convert the buffer output to a string and trim any whitespace
    return output.toString().trim();
  } catch (error) {
    // If an error occurs, throw it with a message indicating the failure
    throw new Error(`Failed to list directory contents: ${error.message}`);
  }
}
