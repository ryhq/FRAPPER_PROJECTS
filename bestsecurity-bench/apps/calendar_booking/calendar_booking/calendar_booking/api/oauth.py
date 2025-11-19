# -*- coding: utf-8 -*-
# OAuth callback handlers for calendar integrations

import frappe
from frappe import _
from calendar_booking.calendar_booking.services.google_calendar import (
    get_authorization_url,
    handle_oauth_callback
)

@frappe.whitelist(allow_guest=True)
def google_authorize():
    """
    Initiate Google Calendar OAuth flow
    Called when user clicks "Connect Google Calendar"
    """
    # Get current user
    user = frappe.session.user
    
    if user == "Guest":
        frappe.throw(_("Please login to connect your Google Calendar"))
    
    # Get site URL for redirect
    site_url = frappe.utils.get_url()
    redirect_uri = f"{site_url}/api/method/calendar_booking.api.oauth.google_callback"
    
    # Get authorization URL
    try:
        auth_url = get_authorization_url(user, redirect_uri)
        
        # Return URL for redirect
        return {
            "success": True,
            "authorization_url": auth_url
        }
    except Exception as e:
        frappe.log_error(message=str(e), title="Google OAuth Authorization Failed")
        frappe.throw(_(f"Failed to generate authorization URL: {str(e)}"))

@frappe.whitelist(allow_guest=True)
def google_callback(code=None, state=None, error=None):
    """
    OAuth callback endpoint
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
        redirect_uri = f"{site_url}/api/method/calendar_booking.api.oauth.google_callback"
        
        # Exchange code for tokens
        integration = handle_oauth_callback(code, redirect_uri, user)
        
        # Trigger initial sync
        from calendar_booking.calendar_booking.services.google_calendar import sync_google_calendar_events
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
            <p><a href="/app/calendar-user-settings/{user}" class="btn btn-primary">Go to Calendar Settings</a></p>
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

@frappe.whitelist()
def disconnect_google_calendar(integration_name):
    """
    Disconnect Google Calendar integration
    """
    integration = frappe.get_doc("Calendar Integration", integration_name)
    
    # Deactivate integration
    integration.is_active = 0
    integration.sync_status = "Disconnected"
    integration.save()
    
    # Optionally delete synced events
    frappe.db.delete("Calendar Event Sync", {
        "integration": integration_name
    })
    
    frappe.db.commit()
    
    return {
        "success": True,
        "message": "Google Calendar disconnected successfully"
    }
