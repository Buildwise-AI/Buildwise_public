import { collection, addDoc, serverTimestamp } from 'firebase/firestore';
import { db } from './firebase';

// Add a document with dynamic email and timestamp
export const addData = async (email) => {
  try {
    const docRef = await addDoc(collection(db, 'demo_users'), {
      email: email, // Add the passed email
      addedAt: serverTimestamp(), // Firestore server timestamp
    });
    console.log('Document written with ID:', docRef.id);
  } catch (error) {
    console.error('Error adding document:', error);
  }
};
