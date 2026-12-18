function uploadImage(event) {
    if (!event.target.files.length) return;

    const reader = new FileReader();
    const file = event.target.files[0];

    reader.onload = (event) => {
        const img = new Image();
        img.onload = () => {
            const canvas = document.createElement('canvas');
            canvas.width = img.width;
            canvas.height = img.height;

            const ctx = canvas.getContext('2d');
            ctx.drawImage(img, 0, 0);

            const dataURL = canvas.toDataURL('image/png');
            const encodedImg = dataURL.replace(/^data:image\/(png|jpg|jpeg);base64,/, '');

            const blob = btoa(encodedImg);
            const a = document.createElement('a');
            a.href = `data:application/octet-stream;base64,${blob}`;
            a.download = `image.${file.name.split('.').pop()}`;

            a.click();
        };
        img.src = event.target.result;
    };

    reader.readAsDataURL(file);
}
