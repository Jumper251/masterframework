// Function to upload an image and encode it to base64
function uploadImage(inputElement) {
    // Get the selected file
    const file = inputElement.files[0];

    // Create a FileReader to read the file
    const reader = new FileReader();

    // Define the callback function for the FileReader
    reader.onload = function (e) {
        // Get the base64 encoded image
        const base64EncodedImage = e.target.result;

        // Create a new Blob object
        const blob = new Blob([base64EncodedImage], { type: 'image/jpeg' });

        // Create a new File object
        const fileObject = new File([blob], file.name, { type: 'image/jpeg' });

        // Create a new FileSaver object
        const fileSaver = new FileSaver();

        // Save the file
        fileSaver.saveAs(fileObject, file.name);
    };

    // Read the file as a data URL
    reader.readAsDataURL(file);
}

// FileSaver class to save the file
class FileSaver {
    constructor() {
        this.supportedTypes = ['image/jpeg', 'image/png', 'image/gif'];
    }

    saveAs(file, fileName) {
        const link = document.createElement('a');
        link.href = URL.createObjectURL(file);
        link.download = fileName;
        link.click();
    }
}
