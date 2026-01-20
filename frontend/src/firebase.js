// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
import { getAnalytics } from "firebase/analytics";
import { getFirestore } from 'firebase/firestore';

// TODO: Add SDKs for Firebase products that you want to use
// https://firebase.google.com/docs/web/setup#available-libraries

// Your web app's Firebase configuration
// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
  apiKey: "AIzaSyDMY-VUxVMDM3LHL1mtjtwgKorA8tnBey0",
  authDomain: "buildwise-37c29.firebaseapp.com",
  projectId: "buildwise-37c29",
  storageBucket: "buildwise-37c29.firebasestorage.app",
  messagingSenderId: "1046606206530",
  appId: "1:1046606206530:web:1a58a36eeff41371167fdb",
  measurementId: "G-T9E25K4E2L"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const analytics = getAnalytics(app);

export const db = getFirestore(app);