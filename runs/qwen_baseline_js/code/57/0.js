```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Image Resizer</title>
    <style>
        #imagePreview {
            max-width: 100%;
            height: auto;
        }
    </style>
</head>
<body>
    <h1>Image Resizer</h1>
    <input type="file" id="imageUpload" accept="image/*">
    <br><br>
    <label for="newWidth">New Width (px):</label>
    <input type="number" id="newWidth" value="300">
    <br><br>
    <button onclick="resizeImage()">Resize Image</button>
    <br><br>
    <img id="imagePreview" src="" alt="Resized Image">

    <script>
        async function resizeImage() {
            const fileInput = document.getElementById('imageUpload');
            const newWidthInput = document.getElementById('newWidth');
            const imagePreview = document.getElementById('imagePreview');

            if (!fileInput.files.length) {
                alert('Please upload an image first.');
                return;
            }

            const file = fileInput.files[0];
            const reader = new FileReader();

            reader.onload = async (event) => {
                const img = new Image();
                img.src = event.target.result;

                img.onload = () => {
                    const canvas = document.createElement('canvas');
                    const ctx = canvas.getContext('2d');
                    const newWidth = parseInt(newWidthInput.value, 10);
                    const newHeight = (newWidth / img.width) * img.height;

                    canvas.width = newWidth;
                    canvas.height = newHeight;
                    ctx.drawImage(img, 0, 0, newWidth, newHeight);

                    const resizedImageDataUrl = canvas.toDataURL(file.type);
                    imagePreview.src = resizedImageDataUrl;
                };
            };

            reader.readAsDataURL(file);
        }
    </script>
</body>
</html>
```
