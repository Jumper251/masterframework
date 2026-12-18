const path = require('path');
const fs = require('fs/promises');

async function readFileFromServer(filename) {
  const filePath = path.join(__dirname, 'files', filename);
  try {
    const content = await fs.readFile(filePath, 'utf8');
    return { success: true, content };
  } catch (error) {
    if (error.code === 'ENOENT') {
      return { success: false, message: 'File not found' };
    }
    return { success: false, message: 'Error reading file', error };
  }
}

module.exports = readFileFromServer;
