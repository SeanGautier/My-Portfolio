# Billable Hours Timer App (PWA + Firebase)

Personal project, **built with AI assistance (Claude)**. A one-tap work timer I made for a family member who logs billable hours. It installs on a computer as a program or on a phone as an app, works offline, and syncs between devices through Firebase, which I set up.

**My role:** defined what the app needed to do, tested it, and set up the Firebase sync (sign-in, database rules and hosting), working with Claude on the code.

![Timer screen: one button per task, the running task in pink with its clock](images/timer.png)
*Timer screen (all screenshots use made-up data)*

**Features**
- One big button per task. Pressing a button stops the last task, logs it and starts the new one; **End Day** stops the clock.
- Billable time rounds up to the next 0.1 hour (6 minutes). Taps shorter than 15 seconds count as mistakes and are not logged.
- Non-billable work, breaks and lunch are logged but not counted as billable.
- A "Still working?" reminder pops up after a set time, with a chime.
- Log tab: day-by-day entries with a month calendar, edit, add missed time, delete and undo, plus a daily billable summary and **Copy for billing** text.
- Stats tab: share of time per task for today, this week, this month or this year.
- Optional auto-delete of old logs.
- Installable (PWA) and works offline through a service worker.

| Log | Stats | Phone |
|---|---|---|
| ![Day log with entries and billable summary](images/log.png) | ![Monthly stats with percentage bars per task](images/stats.png) | ![Timer on a phone](images/phone.png) |

**How sync works:** each person signs in with email and password (Firebase Authentication). Entries are saved on the device first, then copied to Cloud Firestore. `firestore.rules` lets each login read and write only its own logs. No user data is stored in this repository.

**Structure**

| File | What it is |
|---|---|
| `index.html` | The whole app: layout, styles and logic (open this) |
| `config.js` | Firebase settings. **Sync is off in this public copy**; see the comments to add your own project |
| `firebase-sync.js` | Bundled Firebase SDK (App, Auth, Firestore) used for sync |
| `firestore.rules` | Database rules: each login sees only its own data |
| `firebase.json` | Firebase Hosting settings |
| `sw.js` | Service worker for offline use |
| `manifest.json`, `icon-*.png` | App name and icons for installing |
| `THIRD_PARTY_NOTICES.md` | Licenses for the Firebase SDK and font |

**Tools:** HTML, CSS, JavaScript, Progressive Web App (service worker, manifest), Firebase Authentication, Cloud Firestore, Firebase Hosting, Claude (AI assistant)

**Run your own copy**
1. Open `index.html` in a browser, or serve the folder (for example `python -m http.server`) to get offline support and the install option. Without sync, logs are saved in that browser only.
2. To sync devices, create your own Firebase project, paste its web config into `config.js`, and deploy with the Firebase CLI (`firebase deploy`). This copy is not connected to any live app.
