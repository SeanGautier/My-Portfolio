// Sync settings. Sync is OFF in this public copy: the app works fully on one device,
// saving to the browser's local storage.
//
// To sync between devices with your own Firebase project:
//   1. Create a project at https://console.firebase.google.com
//   2. Add a Web app, turn on Authentication (Email/Password) and Cloud Firestore,
//      and create a login for each person under Authentication > Users.
//   3. Replace the line below with the config Firebase gives you, for example:
//      window.HOURS_SYNC = { apiKey: "...", authDomain: "...", projectId: "...",
//                            storageBucket: "...", messagingSenderId: "...", appId: "..." };
//   4. Deploy firestore.rules so each login can read and write only its own logs.
window.HOURS_SYNC = null;
