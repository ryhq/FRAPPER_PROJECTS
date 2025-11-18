# Copyright (c) 2025, Rickson Enock and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from frappe.utils import getdate, get_datetime, now_datetime, add_to_date, time_diff_in_seconds
from datetime import datetime, timedelta
import secrets
import re

class MeetingBooking(Document):
	def validate(self):
		"""Validate meeting booking fields"""
		self.validate_email()
		self.calculate_end_time()  # Calculate end time FIRST
		self.validate_scheduled_times()  # Then validate times
		self.set_assigned_to()
		self.validate_booking_window()
		# Note: Conflict checking will be done in before_insert
  
	def before_insert(self):
		"""Actions before inserting new booking"""
		# Ensure assigned_to is set (should be done in validate, but just in case)
		if not self.assigned_to and self.host_user:
			self.assigned_to = self.host_user
		
		# Make sure end time is calculated BEFORE checking conflicts
		if not self.scheduled_end_time:
			self.calculate_end_time()
		
		self.generate_tokens()
		self.capture_ip_address()
		self.check_conflicts()  # Check conflicts after everything is set
		self.add_history_entry("Created", "System")
  
	def on_update(self):
		"""Actions after updating booking"""
		if self.has_value_changed("status"):
			self.add_history_entry(
				f"Status changed to {self.status}",
				"System"
			)
	
	def validate_email(self):
		"""Validate invitee email format"""
		if not self.invitee_email:
			return
		
		# Simple email validation
		email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
		if not re.match(email_pattern, self.invitee_email):
			frappe.throw(f"Invalid email address: {self.invitee_email}")
	
	def validate_scheduled_times(self):
		"""Ensure end time is after start time"""
		if not self.scheduled_start_time or not self.scheduled_end_time:
			return
		
		# Combine date and time for comparison
		start_datetime = get_datetime(f"{self.scheduled_date} {self.scheduled_start_time}")
		end_datetime = get_datetime(f"{self.scheduled_date} {self.scheduled_end_time}")
		
		if end_datetime <= start_datetime:
			frappe.throw(
				f"End time ({self.scheduled_end_time}) must be after start time ({self.scheduled_start_time})"
			)
		
		# Calculate duration
		duration_seconds = time_diff_in_seconds(end_datetime, start_datetime)
		duration_minutes = duration_seconds / 60
		
		# Warn if very short
		if duration_minutes < 5:
			frappe.msgprint(
				f"Warning: Meeting duration is only {int(duration_minutes)} minutes",
				indicator='orange',
				alert=True
			)
		
		# Warn if very long
		if duration_minutes > 480:  # 8 hours
			frappe.msgprint(
				f"Warning: Meeting duration is {int(duration_minutes/60)} hours. Please confirm this is correct.",
				indicator='orange',
				alert=True
			)
  
	def calculate_end_time(self):
		"""Calculate end time from start time + meeting type duration"""
		if not self.meeting_type or not self.scheduled_start_time:
			return
		
		# If end time is already set AND start time hasn't changed, don't override
		if self.scheduled_end_time and not self.has_value_changed("scheduled_start_time"):
			return
		
		# Get meeting type duration
		duration = frappe.db.get_value("Meeting Type", self.meeting_type, "duration")
		
		if not duration:
			return
		
		# Calculate end time
		start_datetime = get_datetime(f"{self.scheduled_date} {self.scheduled_start_time}")
		end_datetime = add_to_date(start_datetime, minutes=duration)
		
		self.scheduled_end_time = end_datetime.strftime("%H:%M:%S")
	
	def set_assigned_to(self):
		"""Set assigned_to to host_user if not specified"""
		if not self.assigned_to and self.host_user:
			self.assigned_to = self.host_user
	
	def validate_booking_window(self):
		"""Validate booking is within allowed time window"""
		if not self.scheduled_date or not self.scheduled_start_time:
			return
		
		# Get meeting start datetime
		meeting_datetime = get_datetime(f"{self.scheduled_date} {self.scheduled_start_time}")
		current_datetime = now_datetime()
		
		# Check if booking is in the past
		if meeting_datetime < current_datetime:
			frappe.throw("Cannot book meetings in the past")
		
		# Get availability rules for the user
		availability_rules = frappe.get_all(
			"Availability Rule",
			filters={"user": self.host_user},
			fields=["name", "min_notice_hours", "max_days_advance"]
		)
		
		if availability_rules:
			rule = availability_rules[0]
			
			# Check minimum notice
			if rule.get("min_notice_hours"):
				required_notice = timedelta(hours=rule["min_notice_hours"])
				time_until_meeting = meeting_datetime - current_datetime
				
				if time_until_meeting < required_notice:
					hours_needed = rule["min_notice_hours"]
					frappe.throw(
						f"This meeting requires at least {hours_needed} hours advance notice. "
						f"Please select a time slot further in the future."
					)
			
			# Check maximum days advance
			if rule.get("max_days_advance"):
				max_advance = timedelta(days=rule["max_days_advance"])
				time_until_meeting = meeting_datetime - current_datetime
				
				if time_until_meeting > max_advance:
					days_max = rule["max_days_advance"]
					frappe.throw(
						f"Bookings can only be made up to {days_max} days in advance. "
						f"Please select an earlier date."
					)
	
	def check_conflicts_depreciated(self):
		"""Check for conflicting bookings"""
		if not self.scheduled_date or not self.scheduled_start_time or not self.scheduled_end_time:
			return
		
		# Build datetime strings
		start_datetime_str = f"{self.scheduled_date} {self.scheduled_start_time}"
		end_datetime_str = f"{self.scheduled_date} {self.scheduled_end_time}"
		
		# Check for overlapping bookings for the assigned user
		overlapping_bookings = frappe.db.sql("""
			SELECT name, scheduled_start_time, scheduled_end_time
			FROM `tabMeeting Booking`
			WHERE assigned_to = %(user)s
				AND scheduled_date = %(date)s
				AND status NOT IN ('Cancelled', 'No-show')
				AND name != %(current_name)s
				AND (
					(scheduled_start_time < %(end_time)s AND scheduled_end_time > %(start_time)s)
				)
		""", {
			"user": self.assigned_to,
			"date": self.scheduled_date,
			"start_time": self.scheduled_start_time,
			"end_time": self.scheduled_end_time,
			"current_name": self.name or ""
		}, as_dict=True)
		
		if overlapping_bookings:
			conflict = overlapping_bookings[0]
			frappe.throw(
				f"Time slot conflict! This time overlaps with existing booking: {conflict.name} "
				f"({conflict.scheduled_start_time} - {conflict.scheduled_end_time})"
			)
		
		# TODO: Also check external calendar conflicts from Calendar Event Sync
		# This will be implemented in Phase 2.4 (Calendar Sync)
  
	def check_conflicts(self):
		"""Check for conflicting bookings"""
		if not self.scheduled_date or not self.scheduled_start_time or not self.scheduled_end_time:
			frappe.log_error(
				f"Conflict check skipped - missing required fields: "
				f"date={self.scheduled_date}, start={self.scheduled_start_time}, end={self.scheduled_end_time}"
			)
			return
		
		# Build datetime strings
		start_datetime_str = f"{self.scheduled_date} {self.scheduled_start_time}"
		end_datetime_str = f"{self.scheduled_date} {self.scheduled_end_time}"
		
		# Check for overlapping bookings for the assigned user
		# During insert, self.name is None, so we exclude it from the check
		name_condition = ""
		params = {
			"user": self.assigned_to,
			"date": self.scheduled_date,
			"start_time": self.scheduled_start_time,
			"end_time": self.scheduled_end_time
		}
		
		# Only exclude current name if it exists (during update)
		if self.name:
			name_condition = "AND name != %(current_name)s"
			params["current_name"] = self.name
		
		overlapping_bookings = frappe.db.sql(f"""
			SELECT name, scheduled_start_time, scheduled_end_time, invitee_name
			FROM `tabMeeting Booking`
			WHERE assigned_to = %(user)s
				AND scheduled_date = %(date)s
				AND status NOT IN ('Cancelled', 'No-show')
				{name_condition}
				AND (
					(scheduled_start_time < %(end_time)s AND scheduled_end_time > %(start_time)s)
				)
		""", params, as_dict=True)
		
		if overlapping_bookings:
			conflict = overlapping_bookings[0]
			frappe.throw(
				f"Time slot conflict! This time overlaps with existing booking: {conflict.name} "
				f"(with {conflict.invitee_name}) "
				f"scheduled {conflict.scheduled_start_time} - {conflict.scheduled_end_time}"
			)
		
		# TODO: Also check external calendar conflicts from Calendar Event Sync
		# This will be implemented in Phase 2.4 (Calendar Sync)
  
	def generate_tokens(self):
		"""Generate secure tokens for reschedule and cancel actions"""
		if not self.reschedule_token:
			self.reschedule_token = secrets.token_urlsafe(32)
		
		if not self.cancel_token:
			self.cancel_token = secrets.token_urlsafe(32)
	
	def capture_ip_address(self):
		"""Capture IP address for security/spam prevention"""
		if not self.created_from_ip:
			# Try to get IP from request
			try:
				self.created_from_ip = frappe.local.request_ip
			except:
				self.created_from_ip = "Unknown"
	
	def add_history_entry(self, action, action_by, old_datetime=None, new_datetime=None, notes=None):
		"""Add entry to booking history"""
		if not self.booking_history:
			self.booking_history = []
		
		self.append("booking_history", {
			"action": action,
			"action_by": action_by,
			"action_datetime": now_datetime(),
			"old_datetime": old_datetime,
			"new_datetime": new_datetime,
			"notes": notes
		})
	
	def before_cancel(self):
		"""Actions before cancelling booking"""
		self.status = "Cancelled"
		self.add_history_entry("Cancelled", "Host", notes="Booking cancelled")
	
	@frappe.whitelist()
	def mark_as_completed(self):
		"""Mark booking as completed"""
		self.status = "Completed"
		self.add_history_entry("Completed", "Host")
		self.save()
		frappe.msgprint("Meeting marked as completed", indicator="green")
	
	@frappe.whitelist()
	def mark_as_no_show(self):
		"""Mark booking as no-show"""
		self.status = "No-show"
		self.add_history_entry("No-show", "Host", notes="Invitee did not attend")
		self.save()
		frappe.msgprint("Meeting marked as no-show", indicator="orange")