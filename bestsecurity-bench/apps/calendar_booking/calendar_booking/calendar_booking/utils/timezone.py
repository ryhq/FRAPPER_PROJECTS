# -*- coding: utf-8 -*-
# Timezone utility functions for calendar booking system

import frappe
from frappe.utils import get_datetime, now_datetime
from datetime import datetime
import pytz

def get_user_timezone(user):
	"""Get user's configured timezone from Calendar User Settings"""
	timezone = frappe.db.get_value(
		"Calendar User Settings",
		{"user": user},
		"timezone"
	)
	
	return timezone or "UTC"

def convert_to_timezone(datetime, from_timezone, to_timezone):
	"""Convert datetime from one timezone to another"""
	if isinstance(datetime, str):
		datetime = get_datetime(datetime)
	
	# If datetime is naive, assume it's in from_timezone
	if datetime.tzinfo is None:
		from_zone = pytz.timezone(from_timezone)
		datetime = from_zone.localize(datetime)
	
	# Convert to target timezone
	to_zone = pytz.timezone(to_timezone)
	converted = datetime.astimezone(to_zone)
	
	return converted

def get_utc_datetime(datetime, timezone):
	"""Convert local datetime to UTC"""
	return convert_to_timezone(datetime, timezone, "UTC")

def get_local_datetime(datetime, timezone):
	"""Convert UTC datetime to local timezone"""
	return convert_to_timezone(datetime, "UTC", timezone)

def format_time_for_display(time_str, timezone):
	"""Format time for display in user's timezone"""
	# time_str format: "14:00:00"
	from datetime import time
	
	if isinstance(time_str, str):
		hours, minutes, seconds = map(int, time_str.split(':'))
		return f"{hours:02d}:{minutes:02d}"
	
	return time_str

def get_timezone_offset(timezone):
	"""Get timezone offset from UTC in hours"""
	tz = pytz.timezone(timezone)
	offset = tz.utcoffset(datetime.now())
	return offset.total_seconds() / 3600

def get_available_timezones():
	"""Get list of supported timezones"""
	return [
		"Africa/Cairo",
		"America/New_York",
		"America/Los_Angeles",
		"America/Chicago",
		"America/Denver",
		"America/Toronto",
		"Asia/Dubai",
		"Asia/Kolkata",
		"Asia/Shanghai",
		"Asia/Tokyo",
		"Australia/Sydney",
		"Europe/London",
		"Europe/Paris",
		"Europe/Berlin",
		"Europe/Copenhagen",
		"Europe/Stockholm",
		"Europe/Oslo",
		"Europe/Helsinki",
		"Pacific/Auckland",
		"UTC"
	]
