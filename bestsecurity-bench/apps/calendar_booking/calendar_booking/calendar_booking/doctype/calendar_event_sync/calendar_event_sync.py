# Copyright (c) 2025, Rickson Enock and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from frappe.utils import get_datetime, now_datetime
import hashlib
import json

class CalendarEventSync(Document):
	def validate(self):
		"""Validate calendar event sync fields"""
		self.validate_event_times()
		self.validate_integration_status()
		self.generate_sync_hash()
	
	def validate_event_times(self):
		"""Ensure event end is after start"""
		if not self.event_start or not self.event_end:
			frappe.throw("Event start and end times are required")
		
		start_dt = get_datetime(self.event_start)
		end_dt = get_datetime(self.event_end)
		
		if end_dt <= start_dt:
			frappe.throw(
				f"Event end time ({self.event_end}) must be after start time ({self.event_start})"
			)
		
		# Calculate duration
		duration = end_dt - start_dt
		duration_hours = duration.total_seconds() / 3600
		
		# Warn if very long event
		if duration_hours > 12:
			frappe.msgprint(
				f"Event duration is {duration_hours:.1f} hours. Please verify this is correct.",
				indicator='orange',
				alert=True
			)
	
	def validate_integration_status(self):
		"""Ensure the linked integration is active"""
		if not self.integration:
			frappe.throw("Calendar Integration is required")
		
		integration = frappe.get_doc("Calendar Integration", self.integration)
		
		if not integration.is_active:
			frappe.msgprint(
				f"Calendar Integration '{self.integration}' is inactive. "
				"Synced events may not be up to date.",
				indicator='orange',
				alert=True
			)
		
		# Verify user matches
		if integration.user != self.user:
			frappe.throw(
				f"User mismatch: Event user ({self.user}) doesn't match "
				f"integration user ({integration.user})"
			)
	
	def generate_sync_hash(self):
		"""Generate hash for change detection"""
		# Create a hash of the event data to detect changes
		hash_data = {
			"external_event_id": self.external_event_id,
			"event_summary": self.event_summary or "",
			"event_start": str(self.event_start),
			"event_end": str(self.event_end),
			"event_status": self.event_status
		}
		
		# Generate MD5 hash
		hash_string = json.dumps(hash_data, sort_keys=True)
		self.sync_hash = hashlib.md5(hash_string.encode()).hexdigest()
	
	def before_insert(self):
		"""Check for duplicates before inserting"""
		# Check if this external event already exists
		existing = frappe.db.exists(
			"Calendar Event Sync",
			{
				"external_event_id": self.external_event_id,
				"integration": self.integration
			}
		)
		
		if existing:
			frappe.throw(
				f"Event with external ID '{self.external_event_id}' "
				f"already exists for this integration"
			)
		
		# Set last synced to now
		self.last_synced = now_datetime()
	
	def on_update(self):
		"""Update last synced time"""
		if self.has_value_changed("sync_hash"):
			self.last_synced = now_datetime()
	
	@frappe.whitelist()
	def mark_as_busy(self):
		"""Mark event status as busy"""
		self.event_status = "Busy"
		self.save()
		frappe.msgprint("Event marked as busy", indicator='orange')
	
	@frappe.whitelist()
	def mark_as_free(self):
		"""Mark event status as free"""
		self.event_status = "Free"
		self.save()
		frappe.msgprint("Event marked as free", indicator='green')
	
	def check_conflicts_with_bookings(self):
		"""Check if this external event conflicts with internal bookings"""
		# Get overlapping bookings for this user
		start_date = get_datetime(self.event_start).date()
		start_time = get_datetime(self.event_start).time()
		end_time = get_datetime(self.event_end).time()
		
		conflicts = frappe.db.sql("""
			SELECT name, invitee_name, scheduled_start_time, scheduled_end_time
			FROM `tabMeeting Booking`
			WHERE assigned_to = %(user)s
				AND scheduled_date = %(date)s
				AND status NOT IN ('Cancelled', 'No-show')
				AND (
					(scheduled_start_time < %(end_time)s AND scheduled_end_time > %(start_time)s)
				)
		""", {
			"user": self.user,
			"date": start_date,
			"start_time": start_time,
			"end_time": end_time
		}, as_dict=True)
		
		return conflicts