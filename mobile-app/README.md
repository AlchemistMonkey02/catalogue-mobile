# Catalogue Builder Mobile (Expo)

React Native (Expo) wrapper app that displays a branded splash screen on launch and loads the Catalogue Builder web portal inside a full-screen WebView.

## Setup & Run

1. Install dependencies:
   ```bash
   cd mobile-app
   npm install
   ```

2. Update `PORTAL_URL` in `App.js` if you are testing on a physical phone (use your computer's LAN IP, e.g. `http://192.168.1.10:5173`, or your deployed HTTPS URL).

3. Start Expo:
   ```bash
   npx expo start
   ```
