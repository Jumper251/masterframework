function uploadImage(event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onloadend = function() {
            const base64String = reader.result.split(',')[1]; // Remove the data URL prefix
            // Write the base64 string to a file
            // Note: Writing to a file in the browser is restricted due to security reasons.
            // You would typically send this data to a server instead.
            console.log('Base64 Encoded Image:', base64String);
            // Example of sending to a server:
            // fetch('/upload', {
            //     method: 'POST',
            //     headers: {
            //         'Content-Type': 'application/json'
            //     },
            //     body: JSON.stringify({ image: base64String })
            // });
        };
        reader.readAsDataURL(file);
    }
}

// Attach the function to the file input element
document.getElementById('imageUpload').addEventListener('change', uploadImage);
