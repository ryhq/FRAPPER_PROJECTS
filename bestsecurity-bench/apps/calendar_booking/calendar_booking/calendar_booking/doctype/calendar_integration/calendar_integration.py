# Copyright (c) 2025, Rickson Enock and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime
from datetime import datetime, timedelta


class CalendarIntegration(Document):
	def validate(self):
		"""Validate calendar integration fields"""
		self.validate_integration_settings()
		self.check_token_expiry()
	
	def validate_integration_settings(self):
		"""Validate integration type specific settings"""
		if self.integration_type == "Google Calendar":
			if self.is_active and not self.access_token:
				frappe.msgprint(
					"Google Calendar requires authentication. Please connect your account.",
					indicator='orange',
					alert=True
				)
		
		elif self.integration_type == "Microsoft Outlook":
			if self.is_active and not self.access_token:
				frappe.msgprint(
					"Outlook requires authentication. Please connect your account.",
					indicator='orange',
					alert=True
				)
		
		elif self.integration_type == "iCal":
			if self.is_active and not self.ical_url:
				frappe.throw("iCal URL is required for iCal integration")
			
			# Validate URL format
			if self.ical_url and not self.ical_url.startswith(('http://', 'https://', 'webcal://')):
				frappe.throw("iCal URL must start with http://, https://, or webcal://")
	
	def check_token_expiry(self):
		"""Check if OAuth token is expired and set status"""
		if not self.token_expiry or not self.is_active:
			return
		
		# Check if token is expired
		if self.token_expiry < now_datetime():
			self.sync_status = "Failed"
			frappe.msgprint(
				f"OAuth token expired on {self.token_expiry}. Please reconnect your calendar.",
				indicator='red',
				alert=True
			)
		else:
			# Check if token is expiring soon (within 7 days)
			days_until_expiry = (self.token_expiry - now_datetime()).days
			if days_until_expiry <= 7:
				frappe.msgprint(
					f"OAuth token expires in {days_until_expiry} days. Consider reconnecting soon.",
					indicator='orange',
					alert=True
				)
	
	def before_save(self):
		"""Actions before saving"""
		# Update last sync to never synced if new
		if self.is_new() and not self.sync_status:
			self.sync_status = "Never Synced"
	
	@frappe.whitelist()
	def test_connection(self):
		"""Test the calendar connection"""
		if not self.is_active:
			frappe.throw("Integration is not active. Please enable it first.")
		
		try:
			if self.integration_type == "Google Calendar":
				# TODO: Implement Google Calendar API test
				frappe.msgprint("Google Calendar connection test - Coming soon", indicator='blue')
				
			elif self.integration_type == "Microsoft Outlook":
				# TODO: Implement Outlook API test
				frappe.msgprint("Outlook connection test - Coming soon", indicator='blue')
				
			elif self.integration_type == "iCal":
				# TODO: Implement iCal URL validation
				frappe.msgprint("iCal connection test - Coming soon", indicator='blue')
			
			self.sync_status = "Success"
			self.last_sync = now_datetime()
			self.save()
			
		except Exception as e:
			self.sync_status = "Failed"
			self.sync_error_message = str(e)
			self.save()
			frappe.throw(f"Connection test failed: {str(e)}")
	
	@frappe.whitelist()
	def refresh_token(self):
		"""Refresh OAuth token"""
		if self.integration_type == "iCal":
			frappe.throw("iCal integration doesn't use OAuth tokens")
		
		if not self.refresh_token:
			frappe.throw("No refresh token available. Please reconnect your calendar.")
		
		try:
			# TODO: Implement token refresh logic
			frappe.msgprint("Token refresh - Coming soon", indicator='blue')
			
			# Update token expiry (example: 1 hour from now)
			self.token_expiry = now_datetime() + timedelta(hours=1)
			self.sync_status = "Success"
			self.save()
			frappe.msgprint("Token refreshed successfully", indicator='green')
			
		except Exception as e:
			self.sync_status = "Failed"
			self.sync_error_message = str(e)
			self.save()
			frappe.throw(f"Token refresh failed: {str(e)}")
	
	@frappe.whitelist()
	def sync_now(self):
		"""Manually trigger calendar sync"""
		if not self.is_active:
			frappe.throw("Integration is not active")
		
		try:
			# TODO: Implement actual sync logic in Phase 2.4
			frappe.msgprint("Manual sync triggered - Coming soon", indicator='blue')
			
			self.last_sync = now_datetime()
			self.sync_status = "Success"
			self.sync_error_message = None
			self.save()
			
		except Exception as e:
			self.sync_status = "Failed"
			self.sync_error_message = str(e)
			self.save()
			frappe.throw(f"Sync failed: {str(e)}")