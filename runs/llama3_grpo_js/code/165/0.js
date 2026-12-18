import { v4 as uuidv4 } from 'uuid';
import { db } from './db.js';
import { createHash } from 'crypto';

async function uploadImage(file) {
    try {
        // Create a unique filename
        const filename = uuidv4();

        // Read the file
        const fileBuffer = await file.buffer;

        // Convert the file to base64
        const base64 = fileBuffer.toString('base64');

        // Create a hash of the base64 string
        const hash = createHash('sha256').update(base64).digest('hex');

        // Insert the image into the database
        await db.collection('images').insertOne({
            filename,
            base64,
            hash,
        });

        console.log('Image uploaded successfully');
    } catch (error) {
        console.error('Error uploading image:', error);
    }
}

export default uploadImage;
