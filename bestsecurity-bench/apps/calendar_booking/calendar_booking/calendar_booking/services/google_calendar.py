# -*- coding: utf-8 -*-
# Google Calendar Integration Service

import frappe
from frappe import _
from frappe.utils import now_datetime, get_datetime, add_to_date
from datetime import datetime, timedelta
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import json

# Google Calendar API Scopes
SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

def get_authorization_url(user, redirect_uri):
	"""
	Generate Google OAuth authorization URL
	
	NOTE: You need to set up OAuth credentials in Google Cloud Console first:
	1. Go to https://console.cloud.google.com
	2. Create a new project or select existing
	3. Enable Google Calendar API
	4. Create OAuth 2.0 credentials (Web application)
	5. Add authorized redirect URIs
	6. Get Client ID and Client Secret
	"""
	from google_auth_oauthlib.flow import Flow
	
	# Get OAuth credentials from site config
	client_id = frappe.conf.get('google_calendar_client_id')
	client_secret = frappe.conf.get('google_calendar_client_secret')
	
	if not client_id or not client_secret:
		frappe.throw(_(
			"Google Calendar OAuth not configured. "
			"Please add google_calendar_client_id and google_calendar_client_secret to site_config.json"
		))
	
	# Create OAuth flow
	flow = Flow.from_client_config(
		{
			"web": {
				"client_id": client_id,
				"client_secret": client_secret,
				"auth_uri": "https://accounts.google.com/o/oauth2/auth",
				"token_uri": "https://oauth2.googleapis.com/token",
				"redirect_uris": [redirect_uri]
			}
		},
		scopes=SCOPES,
		redirect_uri=redirect_uri
	)
	
	# Generate authorization URL with state parameter
	authorization_url, state = flow.authorization_url(
		access_type='offline',  # Get refresh token
		include_granted_scopes='true',
		prompt='consent',  # Force consent screen to get refresh token
		state=user  # Pass user for callback
	)
	
	return authorization_url

def handle_oauth_callback(authorization_code, redirect_uri, user):
	"""
	Exchange authorization code for access and refresh tokens
	"""
	from google_auth_oauthlib.flow import Flow
	
	client_id = frappe.conf.get('google_calendar_client_id')
	client_secret = frappe.conf.get('google_calendar_client_secret')
	
	# Create flow
	flow = Flow.from_client_config(
		{
			"web": {
				"client_id": client_id,
				"client_secret": client_secret,
				"auth_uri": "https://accounts.google.com/o/oauth2/auth",
				"token_uri": "https://oauth2.googleapis.com/token",
				"redirect_uris": [redirect_uri]
			}
		},
		scopes=SCOPES,
		redirect_uri=redirect_uri
	)
	
	# Exchange code for tokens
	flow.fetch_token(code=authorization_code)
	credentials = flow.credentials
	
	# Calculate token expiry
	token_expiry = now_datetime() + timedelta(seconds=credentials.expiry.timestamp() - datetime.now().timestamp())
	
	# Create or update Calendar Integration
	integration_name = f"Google Calendar - {user}"
	
	if frappe.db.exists("Calendar Integration", integration_name):
		integration = frappe.get_doc("Calendar Integration", integration_name)
	else:
		integration = frappe.get_doc({
			"doctype": "Calendar Integration",
			"integration_name": integration_name,
			"user": user,
			"integration_type": "Google Calendar"
		})
	
	# Store tokens
	integration.access_token = credentials.token
	integration.refresh_token = credentials.refresh_token
	integration.token_expiry = token_expiry
	integration.is_active = 1
	integration.calendar_id = "primary"
	integration.sync_direction = "One-way (Read)"
	integration.sync_status = "Never Synced"
	
	if integration.is_new():
		integration.insert(ignore_permissions=True)
	else:
		integration.save(ignore_permissions=True)
	
	frappe.db.commit()
	
	return integration

def refresh_access_token(integration):
	"""
	Refresh expired access token using refresh token
	"""
	if not integration.refresh_token:
		frappe.throw(_("No refresh token available. Please reconnect your Google Calendar."))
	
	client_id = frappe.conf.get('google_calendar_client_id')
	client_secret = frappe.conf.get('google_calendar_client_secret')
	
	# Create credentials object
	credentials = Credentials(
		token=integration.access_token,
		refresh_token=integration.refresh_token,
		token_uri="https://oauth2.googleapis.com/token",
		client_id=client_id,
		client_secret=client_secret
	)
	
	# Refresh token
	credentials.refresh(Request())
	
	# Update integration
	integration.access_token = credentials.token
	integration.token_expiry = now_datetime() + timedelta(hours=1)  # Google tokens typically last 1 hour
	integration.sync_status = "Success"
	integration.save(ignore_permissions=True)
	frappe.db.commit()
	
	return credentials

def get_credentials(integration):
	"""
	Get valid credentials, refreshing if necessary
	"""
	client_id = frappe.conf.get('google_calendar_client_id')
	client_secret = frappe.conf.get('google_calendar_client_secret')
	
	credentials = Credentials(
		token=integration.access_token,
		refresh_token=integration.refresh_token,
		token_uri="https://oauth2.googleapis.com/token",
		client_id=client_id,
		client_secret=client_secret
	)
	
	# Check if token is expired
	if not credentials.valid:
		if credentials.expired and credentials.refresh_token:
			credentials.refresh(Request())
			
			# Update stored token
			integration.access_token = credentials.token
			integration.token_expiry = now_datetime() + timedelta(hours=1)
			integration.save(ignore_permissions=True)
			frappe.db.commit()
		else:
			frappe.throw(_("Invalid credentials. Please reconnect your Google Calendar."))
	
	return credentials

def fetch_google_calendar_events(integration, days_ahead=60):
	"""
	Fetch events from Google Calendar
	"""
	try:
		# Get valid credentials
		credentials = get_credentials(integration)
		
		# Build Calendar API service
		service = build('calendar', 'v3', credentials=credentials)
		
		# Calculate time range
		now = datetime.utcnow()
		time_min = now.isoformat() + 'Z'  # 'Z' indicates UTC
		time_max = (now + timedelta(days=days_ahead)).isoformat() + 'Z'
		
		# Fetch events
		events_result = service.events().list(
			calendarId=integration.calendar_id or 'primary',
			timeMin=time_min,
			timeMax=time_max,
			maxResults=250,  # Max allowed by Google
			singleEvents=True,
			orderBy='startTime'
		).execute()
		
		events = events_result.get('items', [])
		
		return events
		
	except HttpError as error:
		frappe.log_error(
			message=f"Google Calendar API Error: {str(error)}",
			title="Google Calendar Sync Failed"
		)
		
		integration.sync_status = "Failed"
		integration.sync_error_message = str(error)
		integration.save(ignore_permissions=True)
		frappe.db.commit()
		
		return []

def sync_google_calendar_events(integration):
	"""
	Sync Google Calendar events to Calendar Event Sync DocType
	"""
	try:
		# Fetch events from Google
		google_events = fetch_google_calendar_events(integration)
		
		if not google_events:
			frappe.msgprint(_("No events found in Google Calendar"))
			return
		
		synced_count = 0
		updated_count = 0
		
		for event in google_events:
			# Skip events without start time (all-day events handled differently)
			if 'dateTime' not in event.get('start', {}):
				continue
			
			# Parse event data
			event_id = event['id']
			summary = event.get('summary', 'Untitled Event')
			start = event['start'].get('dateTime')
			end = event['end'].get('dateTime')
			
			# Convert to datetime objects
			start_dt = get_datetime(start)
			end_dt = get_datetime(end)
			
			# Determine if event is busy or free
			transparency = event.get('transparency', 'opaque')
			event_status = "Free" if transparency == 'transparent' else "Busy"
			
			# Check if already synced
			existing = frappe.db.exists(
				"Calendar Event Sync",
				{
					"external_event_id": event_id,
					"integration": integration.name
				}
			)
			
			if existing:
				# Update existing
				sync_record = frappe.get_doc("Calendar Event Sync", existing)
				sync_record.event_summary = summary
				sync_record.event_start = start_dt
				sync_record.event_end = end_dt
				sync_record.event_status = event_status
				sync_record.save(ignore_permissions=True)
				updated_count += 1
			else:
				# Create new
				sync_record = frappe.get_doc({
					"doctype": "Calendar Event Sync",
					"integration": integration.name,
					"user": integration.user,
					"external_event_id": event_id,
					"event_summary": summary,
					"event_start": start_dt,
					"event_end": end_dt,
					"event_status": event_status
				})
				sync_record.insert(ignore_permissions=True)
				synced_count += 1
		
		# Update integration status
		integration.last_sync = now_datetime()
		integration.sync_status = "Success"
		integration.sync_error_message = None
		integration.save(ignore_permissions=True)
		frappe.db.commit()
		
		return {
			"success": True,
			"synced": synced_count,
			"updated": updated_count,
			"total": len(google_events)
		}
		
	except Exception as e:
		frappe.log_error(
			message=str(e),
			title=f"Google Calendar Sync Failed - {integration.name}"
		)
		
		integration.sync_status = "Failed"
		integration.sync_error_message = str(e)
		integration.save(ignore_permissions=True)
		frappe.db.commit()
		
		return {
			"success": False,
			"error": str(e)
		}

@frappe.whitelist()
def test_google_calendar_sync(integration_name):
	"""
	Manually trigger Google Calendar sync (for testing)
	"""
	integration = frappe.get_doc("Calendar Integration", integration_name)
	
	if integration.integration_type != "Google Calendar":
		frappe.throw(_("This is not a Google Calendar integration"))
	
	result = sync_google_calendar_events(integration)
	
	if result.get("success"):
		frappe.msgprint(
			_(f"Synced {result['synced']} new events, updated {result['updated']} existing events"),
			indicator='green'
		)
	else:
		frappe.msgprint(
			_(f"Sync failed: {result.get('error')}"),
			indicator='red'
		)
	
	return result
