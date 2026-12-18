// Get the input file element
const inputElement = document.getElementById('image-input');

// Add event listener to handle file input change
inputElement.addEventListener('change', (event) => {
  // Get the selected file
  const file = event.target.files[0];

  // Check if a file was selected
  if (!file) return;

  // Create a reader to read the file
  const reader = new FileReader();

  // Call when the file is loaded
  reader.onload = (event) => {
    // Get the encoded image
    const encodedImage = event.target.result;

    // Create a blob from the encoded image
    const blob = new Blob([encodedImage], { type: 'image/jpeg' });

    // Save the blob to a file
    saveBlobAsFile(blob, 'uploaded-image.jpg');
  };

  // Read the file as data URL
  reader.readAsDataURL(file);
});

// Function to save a blob as a file
function saveBlobAsFile(blob, fileName) {
  // Create a link to the blob
  const link = document.createElement('a');
  link.href = URL.createObjectURL(blob);
  link.download = fileName;
  link.click();
  URL.revokeObjectURL(link.href);
}
