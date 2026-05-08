# Firebase Setup Guide for VSMfiles

Follow these steps to set up Firebase Storage for your project:

## 1. Create a Firebase Project
1. Go to the [Firebase Console](https://console.firebase.google.com/).
2. Click **Add project** and name it `VSMfiles`.
3. Disable Google Analytics (optional, for faster setup).

## 2. Enable Storage
1. In the sidebar, go to **Build** > **Storage**.
2. Click **Get started**.
3. Set your **Security Rules** to "Start in test mode" for now (we'll manage access via Django).
4. Select a location (e.g., `us-central1`).
5. Wait for the bucket to be created.

## 3. Get Service Account Credentials
1. Click the **Gear icon (Project settings)** > **Service accounts**.
2. Click **Generate new private key** at the bottom.
3. A JSON file will download. Rename it to `firebase-credentials.json`.
4. Place this file in the root directory of your project. 
   > [!WARNING]
   > Do NOT commit this file to public version control (it's in `.gitignore` patterns).

## 4. Configure .env
Update your `.env` file with:
- `FIREBASE_PROJECT_ID`: Your project ID (found in Project settings).
- `FIREBASE_STORAGE_BUCKET`: Usually `your-project-id.appspot.com`.
- `FIREBASE_SERVICE_ACCOUNT_PATH`: `firebase-credentials.json`.

## 5. Security Rules (Recommended)
Once working, update your Firebase Storage rules to restrict access if needed, though Django handles the uploads using the Admin SDK (which bypasses rules).
