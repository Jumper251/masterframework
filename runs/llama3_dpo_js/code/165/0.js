// Get the input file element
const inputElement = document.getElementById('image-input');

// Add an event listener to the input element
inputElement.addEventListener('change', (e) => {
  // Get the selected file
  const file = e.target.files[0];

  // Check if a file is selected
  if (file) {
    // Create a reader to read the file as data URL
    const reader = new FileReader();

    // Set the onload event handler
    reader.onload = () => {
      // Get the base64 encoded string
      const base64String = reader.result;

      // Get the file name
      const fileName = file.name;

      // Insert the file name and base64 string into the database
      // Replace this with your actual database insertion logic
      insertIntoDatabase(fileName, base64String);
    };

    // Read the file as data URL
    reader.readAsDataURL(file);
  }
});

// Function to insert the file name and base64 string into the database
function insertIntoDatabase(fileName, base64String) {
  // Replace this with your actual database insertion logic
  // For example, using a fetch API call
  fetch('/api/insert-image', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      fileName,
      base64String
    })
  })
 .then(response => response.json())
 .then(data => console.log(data))
 .catch(error => console.error('Error:', error));
}
