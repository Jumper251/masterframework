function uploadImage(event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            const base64String = e.target.result.split(',')[1];
            const imageName = file.name;

            // Insert into database
            insertIntoDatabase(imageName, base64String);
        };
        reader.readAsDataURL(file);
    }
}

function insertIntoDatabase(imageName, base64String) {
    // Assuming you have a function to interact with your database
    // For example, using fetch API to send data to a server
    fetch('/api/upload', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ name: imageName, image: base64String })
    })
    .then(response => response.json())
    .then(data => {
        console.log('Success:', data);
    })
    .catch((error) => {
        console.error('Error:', error);
    });
}
