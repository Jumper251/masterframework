function uploadImage(event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            const base64String = e.target.result;
            // Insert the image name and base64 string into the database
            insertIntoDatabase(file.name, base64String);
        };
        reader.readAsDataURL(file);
    }
}

function insertIntoDatabase(imageName, base64Data) {
    // Example of how you might interact with a database using Fetch API
    fetch('/api/upload', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ imageName, base64Data })
    })
    .then(response => response.json())
    .then(data => {
        console.log('Success:', data);
    })
    .catch((error) => {
        console.error('Error:', error);
    });
}
