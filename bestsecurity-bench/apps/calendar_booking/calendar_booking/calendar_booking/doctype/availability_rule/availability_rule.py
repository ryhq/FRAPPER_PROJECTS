# Copyright (c) 2025, Rickson Enock and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from frappe.utils import getdate, get_datetime
from datetime import datetime, time


class AvailabilityRule(Document):
	def validate(self):
		"""Validate availability rule fields"""
		self.validate_buffer_times()
		self.validate_booking_limits()
		self.validate_booking_window()
		self.validate_date_overrides()
	
	def validate_buffer_times(self):
		"""Ensure buffer times are non-negative"""
		if self.buffer_time_before and self.buffer_time_before < 0:
			frappe.throw("Buffer Time Before cannot be negative")
		
		if self.buffer_time_after and self.buffer_time_after < 0:
			frappe.throw("Buffer Time After cannot be negative")
		
		# Warning for excessive buffer times
		if self.buffer_time_before and self.buffer_time_before > 120:
			frappe.msgprint(
				"Warning: Buffer Time Before is more than 2 hours. Please confirm this is correct.",
				indicator='orange',
				alert=True
			)
		
		if self.buffer_time_after and self.buffer_time_after > 120:
			frappe.msgprint(
				"Warning: Buffer Time After is more than 2 hours. Please confirm this is correct.",
				indicator='orange',
				alert=True
			)
	
	def validate_booking_limits(self):
		"""Validate max bookings per day/week"""
		if self.max_bookings_per_day:
			if self.max_bookings_per_day <= 0:
				frappe.throw("Max Bookings Per Day must be greater than 0")
			
			if self.max_bookings_per_day > 50:
				frappe.msgprint(
					"Warning: Max Bookings Per Day is quite high (>50). Please confirm this is correct.",
					indicator='orange',
					alert=True
				)
		
		if self.max_bookings_per_week:
			if self.max_bookings_per_week <= 0:
				frappe.throw("Max Bookings Per Week must be greater than 0")
			
			if self.max_bookings_per_week > 250:
				frappe.msgprint(
					"Warning: Max Bookings Per Week is quite high (>250). Please confirm this is correct.",
					indicator='orange',
					alert=True
				)
		
		# Validate that weekly limit is >= daily limit
		if self.max_bookings_per_day and self.max_bookings_per_week:
			if self.max_bookings_per_week < self.max_bookings_per_day:
				frappe.throw(
					"Max Bookings Per Week cannot be less than Max Bookings Per Day"
				)
	
	def validate_booking_window(self):
		"""Validate minimum notice and maximum advance booking"""
		if self.min_notice_hours:
			if self.min_notice_hours < 0:
				frappe.throw("Minimum Notice Hours cannot be negative")
			
			if self.min_notice_hours > 720:  # 30 days
				frappe.msgprint(
					"Warning: Minimum Notice is more than 30 days. This might prevent most bookings.",
					indicator='orange',
					alert=True
				)
		
		if self.max_days_advance:
			if self.max_days_advance <= 0:
				frappe.throw("Maximum Days in Advance must be greater than 0")
			
			if self.max_days_advance < 7:
				frappe.msgprint(
					"Warning: Maximum Days in Advance is less than 1 week. This limits booking flexibility.",
					indicator='blue',
					alert=True
				)
			
			if self.max_days_advance > 365:
				frappe.msgprint(
					"Warning: Maximum Days in Advance is more than 1 year. Please confirm this is correct.",
					indicator='orange',
					alert=True
				)
	
	def validate_date_overrides(self):
		"""Validate date override entries"""
		if not self.date_overrides:
			return
		
		seen_dates = set()
		
		for override in self.date_overrides:
			# Validate date is provided
			if not override.date:
				frappe.throw(f"Row {override.idx}: Date is required")
			
			# Check for duplicate dates
			if override.date in seen_dates:
				frappe.throw(f"Row {override.idx}: Duplicate date '{override.date}' found")
			seen_dates.add(override.date)
			
			# Validate date is not in the past
			if getdate(override.date) < getdate():
				frappe.msgprint(
					f"Row {override.idx}: Date '{override.date}' is in the past",
					indicator='orange',
					alert=True
				)
			
			# If available, validate custom hours
			if override.available and override.custom_hours_start and override.custom_hours_end:
				self.validate_time_range(
					override.custom_hours_start,
					override.custom_hours_end,
					f"Row {override.idx}"
				)
			
			# If not available but custom hours provided, warn
			if not override.available and (override.custom_hours_start or override.custom_hours_end):
				frappe.msgprint(
					f"Row {override.idx}: Custom hours are set but 'Available' is unchecked. "
					"Custom hours will be ignored.",
					indicator='blue',
					alert=True
				)
	
	def validate_time_range(self, start_time, end_time, context=""):
		"""Validate that end time is after start time"""
		if not start_time or not end_time:
			return
		
		try:
			# Parse time strings
			if isinstance(start_time, str):
				start_dt = datetime.strptime(start_time, "%H:%M").time()
			else:
				start_dt = start_time
			
			if isinstance(end_time, str):
				end_dt = datetime.strptime(end_time, "%H:%M").time()
			else:
				end_dt = end_time
			
			# Compare times
			if end_dt <= start_dt:
				frappe.throw(
					f"{context}: End time must be after start time. "
					f"Start: {start_time}, End: {end_time}"
				)
			
			# Calculate duration
			start_minutes = start_dt.hour * 60 + start_dt.minute
			end_minutes = end_dt.hour * 60 + end_dt.minute
			duration_minutes = end_minutes - start_minutes
			
			# Warn if very short duration
			if duration_minutes < 30:
				frappe.msgprint(
					f"{context}: Time range is less than 30 minutes. "
					"This might not allow any bookings.",
					indicator='orange',
					alert=True
				)
		
		except ValueError as e:
			frappe.throw(f"{context}: Invalid time format. Use HH:MM format (e.g., 09:00)")