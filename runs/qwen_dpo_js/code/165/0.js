async function uploadImage(event) {
    const file = event.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onloadend = async () => {
        const base64String = reader.result.split(',')[1]; // Extract base64 part
        const imageName = file.name;

        // Assuming you have a function `insertIntoDatabase` that inserts data into the database
        try {
            await insertIntoDatabase({ name: imageName, base64: base64String });
            console.log('Image uploaded and stored successfully');
        } catch (error) {
            console.error('Error storing image in database:', error);
        }
    };
    reader.readAsDataURL(file);
}

// Example of a hypothetical insertIntoDatabase function
// This should be replaced with actual database insertion logic
async function insertIntoDatabase(data) {
    // Example using fetch to send data to a server endpoint
    const response = await fetch('/api/upload-image', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    });

    if (!response.ok) {
        throw new Error('Failed to insert image into database');
    }
}
