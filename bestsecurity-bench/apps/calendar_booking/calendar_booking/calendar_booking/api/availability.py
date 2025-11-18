# -*- coding: utf-8 -*-
# Availability calculation API for calendar booking system

import frappe
from frappe import _
from frappe.utils import getdate, get_datetime, now_datetime
from datetime import datetime, timedelta, date
from calendar_booking.calendar_booking.utils.timezone import get_user_timezone, convert_to_timezone
from calendar_booking.calendar_booking.utils.calendar_helpers import (
	parse_working_hours,
	is_working_day,
	get_working_hours_for_day,
	generate_time_slots,
	check_time_overlap,
	get_date_override,
	is_date_available
)

@frappe.whitelist(allow_guest=True)
def get_meeting_types(user_slug):
	"""
	Get active meeting types for a user
	Public endpoint - no authentication required
	"""
	# Get user from slug
	user = frappe.db.get_value(
		"Calendar User Settings",
		{"public_slug": user_slug},
		"user"
	)
	
	if not user:
		frappe.throw(_("User not found with slug: {0}").format(user_slug))
	
	# Get active meeting types
	meeting_types = frappe.get_all(
		"Meeting Type",
		filters={
			"user": user,
			"is_active": 1
		},
		fields=[
			"name",
			"slug",
			"meeting_name",
			"description",
			"duration",
			"color",
			"location_type",
			"price",
			"currency",
			"booking_url"
		],
		order_by="creation asc"
	)
	
	return {
		"success": True,
		"user_slug": user_slug,
		"meeting_types": meeting_types
	}

@frappe.whitelist(allow_guest=True)
def get_available_dates(user_slug, meeting_type_slug, year, month):
	"""
	Get dates with availability for a given month
	Returns list of dates that have at least one available slot
	"""
	# Get user
	user = frappe.db.get_value(
		"Calendar User Settings",
		{"public_slug": user_slug},
		"user"
	)
	
	if not user:
		frappe.throw(_("User not found"))
	
	# Get meeting type
	meeting_type = frappe.db.get_value(
		"Meeting Type",
		{"slug": meeting_type_slug, "user": user},
		["name", "duration"],
		as_dict=True
	)
	
	if not meeting_type:
		frappe.throw(_("Meeting type not found"))
	
	# Get user settings
	user_settings = frappe.get_doc("Calendar User Settings", user)
	working_hours = parse_working_hours(user_settings.working_hours_json)
	
	# Get availability rules
	availability_rules = frappe.get_all(
		"Availability Rule",
		filters={"user": user},
		fields=["name", "min_notice_hours", "max_days_advance"]
	)
	
	# Calculate date range for the month
	year = int(year)
	month = int(month)
	
	# First day of month
	start_date = date(year, month, 1)
	
	# Last day of month
	if month == 12:
		end_date = date(year + 1, 1, 1) - timedelta(days=1)
	else:
		end_date = date(year, month + 1, 1) - timedelta(days=1)
	
	# Get current date
	today = getdate()
	
	# Apply min notice and max advance constraints
	min_date = today
	max_date = today + timedelta(days=365)  # Default 1 year
	
	if availability_rules:
		rule = availability_rules[0]
		if rule.get("min_notice_hours"):
			min_date = today + timedelta(hours=rule["min_notice_hours"] / 24)
		if rule.get("max_days_advance"):
			max_date = today + timedelta(days=rule["max_days_advance"])
	
	# Limit to requested month and availability window
	start_date = max(start_date, min_date.date() if hasattr(min_date, 'date') else min_date)
	end_date = min(end_date, max_date.date() if hasattr(max_date, 'date') else max_date)
	
	# Check each date in range
	available_dates = []
	current_date = start_date
	
	while current_date <= end_date:
		# Check if date has availability
		date_override = get_date_override(user, current_date, availability_rules)
		
		if is_date_available(current_date, working_hours, date_override):
			# Quick check: does this date have any possible slots?
			# (More detailed check happens in get_available_slots)
			available_dates.append(str(current_date))
		
		current_date += timedelta(days=1)
	
	return {
		"success": True,
		"user_slug": user_slug,
		"meeting_type_slug": meeting_type_slug,
		"year": year,
		"month": month,
		"available_dates": available_dates,
		"timezone": user_settings.timezone
	}

@frappe.whitelist(allow_guest=True)
def get_available_slots(user_slug, meeting_type_slug, date_str, visitor_timezone=None):
	"""
	Get available time slots for a specific date
	Returns slots in visitor's timezone
	"""
	# Get user
	user = frappe.db.get_value(
		"Calendar User Settings",
		{"public_slug": user_slug},
		"user"
	)
	
	if not user:
		frappe.throw(_("User not found"))
	
	# Get meeting type
	meeting_type = frappe.get_doc("Meeting Type", {
		"slug": meeting_type_slug,
		"user": user
	})
	
	# Get user settings
	user_settings = frappe.get_doc("Calendar User Settings", user)
	user_timezone = user_settings.timezone
	visitor_timezone = visitor_timezone or user_timezone
	
	# Parse date
	target_date = getdate(date_str)
	
	# Get working hours
	working_hours = parse_working_hours(user_settings.working_hours_json)
	
	# Check if it's a working day
	if not is_working_day(target_date, working_hours):
		return {
			"success": True,
			"available_slots": [],
			"message": "Not a working day"
		}
	
	# Get working hours for this day
	start_time, end_time = get_working_hours_for_day(target_date, working_hours)
	
	if not start_time or not end_time:
		return {
			"success": True,
			"available_slots": [],
			"message": "No working hours defined"
		}
	
	# Get availability rules
	availability_rules = frappe.get_all(
		"Availability Rule",
		filters={"user": user},
		fields=["name", "buffer_time_before", "buffer_time_after", "max_bookings_per_day"]
	)
	
	buffer_before = 0
	buffer_after = 0
	max_bookings = None
	
	if availability_rules:
		rule = availability_rules[0]
		buffer_before = rule.get("buffer_time_before") or 0
		buffer_after = rule.get("buffer_time_after") or 0
		max_bookings = rule.get("max_bookings_per_day")
	
	# Check date override
	date_override = get_date_override(user, target_date, availability_rules)
	if date_override:
		if not date_override.available:
			return {
				"success": True,
				"available_slots": [],
				"message": date_override.reason or "Not available on this date"
			}
		
		# Use custom hours if provided
		if date_override.custom_hours_start and date_override.custom_hours_end:
			start_time = date_override.custom_hours_start
			end_time = date_override.custom_hours_end
	
	# Generate all possible time slots
	all_slots = generate_time_slots(
		start_time,
		end_time,
		meeting_type.duration,
		buffer_before,
		buffer_after
	)
	
	# Get existing bookings for this date
	existing_bookings = frappe.get_all(
		"Meeting Booking",
		filters={
			"assigned_to": user,
			"scheduled_date": target_date,
			"status": ["not in", ["Cancelled", "No-show"]]
		},
		fields=["scheduled_start_time", "scheduled_end_time"]
	)
	
	# Check max bookings limit
	if max_bookings and len(existing_bookings) >= max_bookings:
		return {
			"success": True,
			"available_slots": [],
			"message": f"Maximum bookings ({max_bookings}) reached for this day"
		}
	
	# Filter out conflicting slots
	available_slots = []
	
	for slot in all_slots:
		is_available = True
		
		# Check against existing bookings
		for booking in existing_bookings:
			if check_time_overlap(
				slot["start"],
				slot["end"],
				str(booking.scheduled_start_time),
				str(booking.scheduled_end_time)
			):
				is_available = False
				break
		
		if is_available:
			available_slots.append(slot)
	
	# TODO: Also check external calendar conflicts (Phase 2.4)
	
	return {
		"success": True,
		"date": date_str,
		"user_timezone": user_timezone,
		"visitor_timezone": visitor_timezone,
		"available_slots": available_slots
	}
