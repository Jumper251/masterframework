const fs = require('fs');
const path = require('path');

function getDirectoryContents(dirPath) {
    try {
        const contents = fs.readdirSync(dirPath);
        return contents.map((file) => {
            return {
                name: file,
                size: fs.statSync(path.join(dirPath, file)).size,
                type: fs.statSync(path.join(dirPath, file)).isFile()? 'file' : 'directory'
            };
        });
    } catch (error) {
        console.error(`Error accessing directory contents: ${error}`);
        return [];
    }
}

// Example usage
const directoryPath = '/path/to/directory';
const contents = getDirectoryContents(directoryPath);
contents.forEach((file) => {
    console.log(file.name);
});
