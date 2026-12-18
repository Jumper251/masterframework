function uploadImage(event) {
  const file = event.target.files[0];
  if (file && file.type.startsWith('image/')) {
    const reader = new FileReader();
    reader.onload = function(e) {
      const encodedImage = e.target.result;
      // Assuming you have a function writeToFile that takes base64 data and writes it to a file
      writeToFile(encodedImage);
    };
    reader.readAsDataURL(file); // Read the file as a Data URL (base64)
  }
}

// Example implementation of writeToFile
function writeToFile(base64Data) {
  // This is a placeholder function.
  // In actual use, you would need to implement this to handle file writing,
  // possibly using Node.js's fs module or a similar approach in the browser.
  console.log("File saved:", base64Data);
}
