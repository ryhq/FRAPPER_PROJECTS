# Google Calendar OAuth Setup Guide

## Step 1: Google Cloud Console Setup

1. Go to: https://console.cloud.google.com
2. Sign in with your Google account
3. Create a new project:
   - Click "Select a project" → "New Project"
   - Name: "Bifrost Calendar Booking"
   - Click "Create"

## Step 2: Enable Google Calendar API

1. In the project, go to "APIs & Services" → "Library"
2. Search for "Google Calendar API"
3. Click on it and click "Enable"

## Step 3: Create OAuth Credentials

1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "OAuth client ID"
3. If prompted, configure OAuth consent screen first:
   - User Type: External
   - App name: "Bifrost Calendar Booking"
   - User support email: your email
   - Developer contact: your email
   - Scopes: Add "Google Calendar API" (readonly)
   - Test users: Add your email
   - Click "Save and Continue"

4. Create OAuth Client ID:
   - Application type: "Web application"
   - Name: "Bifrost Calendar"
   - Authorized redirect URIs: Add these:
     * http://bestsecurity.local:8001/api/method/calendar_booking.api.oauth.google_callback
     * http://localhost:8001/api/method/calendar_booking.api.oauth.google_callback
   - Click "Create"

5. **IMPORTANT**: Copy your credentials:
   - Client ID (looks like: 123456789-abcdef.apps.googleusercontent.com)
   - Client Secret (looks like: GOCSPX-abc123def456)

## Step 4: Add Credentials to Frappe

Open terminal and run:
```bash
cd ~/Documents/FRAPPER_PROJECTS/bestsecurity-bench
bench --site bestsecurity.local set-config google_calendar_client_id "YOUR_CLIENT_ID_HERE"
bench --site bestsecurity.local set-config google_calendar_client_secret "YOUR_CLIENT_SECRET_HERE"
bench restart
```

Replace YOUR_CLIENT_ID_HERE and YOUR_CLIENT_SECRET_HERE with your actual values.

## Step 5: Verify Configuration
```bash
bench --site bestsecurity.local console
```

Then run:
```python
import frappe
print(f"Client ID: {frappe.conf.get('google_calendar_client_id')}")
print(f"Client Secret: {frappe.conf.get('google_calendar_client_secret')}")
```

If you see your credentials, you're ready!

---

**Keep your Client ID and Client Secret safe - don't share them publicly!**
