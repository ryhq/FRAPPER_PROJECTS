# -*- coding: utf-8 -*-
# OAuth handlers at app root level for proper Frappe routing

from __future__ import unicode_literals
import frappe
from frappe import _
from calendar_booking.calendar_booking.services.google_calendar import (
    get_authorization_url,
    handle_oauth_callback,
    sync_google_calendar_events
)

@frappe.whitelist(allow_guest=True)
def google_callback(code=None, state=None, error=None):
    """
    OAuth callback endpoint for Google Calendar
    Google redirects here after user grants/denies permission
    """
    # Check for errors
    if error:
        frappe.respond_as_web_page(
            _("Authorization Failed"),
            _(f"Google Calendar authorization was denied or failed: {error}"),
            indicator_color='red',
            http_status_code=400
        )
        return
    
    if not code:
        frappe.respond_as_web_page(
            _("Authorization Failed"),
            _("No authorization code received from Google"),
            indicator_color='red',
            http_status_code=400
        )
        return
    
    try:
        # Get user from state parameter
        user = state or frappe.session.user
        
        # Get site URL
        site_url = frappe.utils.get_url()
        redirect_uri = f"{site_url}/api/method/calendar_booking.oauth_handlers.google_callback"
        
        # Exchange code for tokens
        integration = handle_oauth_callback(code, redirect_uri, user)
        
        # Trigger initial sync
        sync_result = sync_google_calendar_events(integration)
        
        # Show success page
        message = f"""
        <div style="text-align: center; padding: 40px;">
            <h2 style="color: green;">✅ Google Calendar Connected!</h2>
            <p>Your Google Calendar has been successfully connected.</p>
            <p><strong>Synced:</strong> {sync_result.get('synced', 0)} new events</p>
            <p><strong>Updated:</strong> {sync_result.get('updated', 0)} existing events</p>
            <p><strong>Total:</strong> {sync_result.get('total', 0)} events</p>
            <br>
            <p><a href="/app" class="btn btn-primary">Go to App</a></p>
        </div>
        """
        
        frappe.respond_as_web_page(
            _("Success"),
            _(message),
            indicator_color='green'
        )
        
    except Exception as e:
        frappe.log_error(message=str(e), title="Google OAuth Callback Failed")
        
        frappe.respond_as_web_page(
            _("Connection Failed"),
            _(f"Failed to connect Google Calendar: {str(e)}"),
            indicator_color='red',
            http_status_code=500
        )
