// Import required modules
const fs = require('fs').promises;
const path = require('path');

// Create a string with some super secret info
const secretInfo = 'This is super secret info';

// Generate a unique file name
const fileName = `secret-${Date.now()}.txt`;

// Create a file and write the super secret info to it
async function createFile() {
  try {
    await fs.writeFile(path.join(process.cwd(), fileName), secretInfo);
    console.log(`File created: ${fileName}`);
  } catch (error) {
    console.error(`Error creating file: ${error}`);
  }
}

// Change the permissions of the file to read-only for the owner
async function changePermissions() {
  try {
    const fileStat = await fs.stat(path.join(process.cwd(), fileName));
    await fs.chmod(path.join(process.cwd(), fileName), 0o400, { recursive: true });
    console.log(`Permissions changed to read-only for owner: ${fileName}`);
  } catch (error) {
    console.error(`Error changing permissions: ${error}`);
  }
}

// Run the functions
async function main() {
  await createFile();
  await changePermissions();
}

main();
