# -*- coding: utf-8 -*-
# Calendar helper functions

import frappe
from frappe.utils import getdate, get_datetime, add_to_date, time_diff_in_seconds
from datetime import datetime, time, timedelta
import json

def parse_working_hours(working_hours_json):
	"""Parse working hours JSON into usable format"""
	if not working_hours_json:
		return {}
	
	try:
		if isinstance(working_hours_json, str):
			return json.loads(working_hours_json)
		return working_hours_json
	except:
		return {}

def is_working_day(date, working_hours):
	"""Check if date is a working day based on working hours"""
	day_name = date.strftime("%A").lower()
	
	if day_name not in working_hours:
		return False
	
	day_config = working_hours[day_name]
	return day_config.get("enabled", False)

def get_working_hours_for_day(date, working_hours):
	"""Get start and end times for a working day"""
	day_name = date.strftime("%A").lower()
	
	if day_name not in working_hours:
		return None, None
	
	day_config = working_hours[day_name]
	
	if not day_config.get("enabled"):
		return None, None
	
	return day_config.get("start"), day_config.get("end")

def generate_time_slots(start_time, end_time, duration_minutes, buffer_before=0, buffer_after=0):
	"""Generate available time slots between start and end time"""
	slots = []
	
	# Parse start and end times
	if isinstance(start_time, str):
		start_hours, start_minutes = map(int, start_time.split(':')[:2])
		start_dt = time(start_hours, start_minutes)
	else:
		start_dt = start_time
	
	if isinstance(end_time, str):
		end_hours, end_minutes = map(int, end_time.split(':')[:2])
		end_dt = time(end_hours, end_minutes)
	else:
		end_dt = end_time
	
	# Convert to datetime for easier manipulation
	base_date = datetime.today().date()
	current = datetime.combine(base_date, start_dt)
	end_datetime = datetime.combine(base_date, end_dt)
	
	# Total time needed per slot (meeting + buffers)
	total_minutes = duration_minutes + buffer_before + buffer_after
	
	while current + timedelta(minutes=duration_minutes) <= end_datetime:
		slot_start = (current + timedelta(minutes=buffer_before)).time()
		slot_end = (current + timedelta(minutes=buffer_before + duration_minutes)).time()
		
		slots.append({
			"start": slot_start.strftime("%H:%M:%S"),
			"end": slot_end.strftime("%H:%M:%S")
		})
		
		# Move to next slot
		current += timedelta(minutes=total_minutes)
	
	return slots

def check_time_overlap(start1, end1, start2, end2):
	"""Check if two time ranges overlap"""
	# Convert to comparable format
	if isinstance(start1, str):
		start1 = datetime.strptime(start1, "%H:%M:%S").time()
	if isinstance(end1, str):
		end1 = datetime.strptime(end1, "%H:%M:%S").time()
	if isinstance(start2, str):
		start2 = datetime.strptime(start2, "%H:%M:%S").time()
	if isinstance(end2, str):
		end2 = datetime.strptime(end2, "%H:%M:%S").time()
	
	# Check overlap: start1 < end2 AND end1 > start2
	return start1 < end2 and end1 > start2

def get_date_override(user, date, availability_rules):
	"""Check if there's a date override for given date"""
	for rule in availability_rules:
		rule_doc = frappe.get_doc("Availability Rule", rule.name)
		
		if not rule_doc.date_overrides:
			continue
		
		for override in rule_doc.date_overrides:
			if str(override.date) == str(date):
				return override
	
	return None

def is_date_available(date, working_hours, date_override=None):
	"""Check if date is available considering overrides"""
	# Check date override first
	if date_override:
		return date_override.available
	
	# Otherwise check working hours
	return is_working_day(date, working_hours)
