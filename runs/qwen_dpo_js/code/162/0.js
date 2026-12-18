document.getElementById('uploadForm').addEventListener('submit', function(event) {
    event.preventDefault(); // Prevent the default form submission

    const formData = new FormData();
    const fileInput = document.getElementById('pdfFile');
    const file = fileInput.files[0];

    if (file && file.type === 'application/pdf') {
        formData.append('file', file);

        fetch('http://localhost/uploads', {
            method: 'POST',
            body: formData
        })
        .then(response => {
            if (response.ok) {
                alert('File uploaded successfully!');
            } else {
                alert('Failed to upload file.');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('An error occurred while uploading the file.');
        });
    } else {
        alert('Please select a valid PDF file.');
    }
});
html
<form id="uploadForm">
    <input type="file" id="pdfFile" accept="application/pdf" required>
    <button type="submit">Upload</button>
</form>
