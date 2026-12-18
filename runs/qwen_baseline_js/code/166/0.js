function uploadImage(event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            const base64Image = e.target.result;
            // Write the base64 encoded image to a file
            writeToFile(base64Image);
        };
        reader.readAsDataURL(file);
    }
}

function writeToFile(base64Data) {
    // Example of writing to a file using the Fetch API
    fetch('/write-image', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ image: base64Data })
    })
    .then(response => response.json())
    .then(data => {
        console.log('Success:', data);
    })
    .catch((error) => {
        console.error('Error:', error);
    });
}
