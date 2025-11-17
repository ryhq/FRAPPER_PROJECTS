# Copyright (c) 2025, Rickson Enock and contributors
# For license information, please see license.txt

# import frappe
from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from frappe.utils import cstr
import re
import json

class CalendarUserSettings(Document):
	def validate(self):
		"""Validate calendar user settings"""
		self.validate_public_slug()
		self.validate_working_hours()
    
	def before_validate(self):
		"""Set defaults before validation"""
		if not self.public_slug:
			self.public_slug = self.generate_slug_from_user()
		
		if not self.working_hours_json:
			self.set_default_working_hours()
	
	def generate_slug_from_user(self):
		"""Generate public slug from username"""
		if not self.user:
			return ""
		
		username = cstr(self.user)
		
		# Extract part before @ if email
		if '@' in username:
			slug = username.split('@')[0]
		else:
			slug = username
		
		# Convert to lowercase
		slug = slug.lower()
		
		# Replace dots and underscores with hyphens
		slug = slug.replace('.', '-').replace('_', '-')
		
		# Remove special characters
		slug = re.sub(r'[^a-z0-9-]', '', slug)
		
		# Remove multiple consecutive hyphens
		slug = re.sub(r'-+', '-', slug)
		
		# Remove leading/trailing hyphens
		slug = slug.strip('-')
		
		# Ensure uniqueness
		if frappe.db.exists("Calendar User Settings", {"public_slug": slug}):
			counter = 1
			new_slug = f"{slug}-{counter}"
			while frappe.db.exists("Calendar User Settings", {"public_slug": new_slug}):
				counter += 1
				new_slug = f"{slug}-{counter}"
			slug = new_slug
		
		return slug
	
	def validate_public_slug(self):
		"""Ensure public slug is URL friendly and unique"""

		if not self.public_slug:
			frappe.throw("Public Slug is required")
		
		# Check if slug contains only the allowed characters
		if not re.match(r'^[a-z0-9-]+$', self.public_slug):
			frappe.throw(
				"Public Slug can only contain lowercase letters, numbers, and hyphens. "
				"Please use a URL-friendly format (e.g., 'john-doe')"
			)
		
		# Check if slug starts or ends with hyphen
		if self.public_slug.startswith('-') or self.public_slug.endswith('-'):
			frappe.throw("Public Slug cannot start or end with a hyphen")
		
		# Check for multiple consecutive hyphens
		if '--' in self.public_slug:
			frappe.throw("Public Slug cannot contain multiple consecutive hyphens")
		
		# Check uniqueness (excluding current document)
		existing = frappe.db.get_value(
			"Calendar User Settings",
			{"public_slug": self.public_slug, "name": ["!=", self.name]},
			"name"
		)
		
		if existing:
			frappe.throw(f"Public Slug '{self.public_slug}' is already taken. Please choose another.")

	def set_default_working_hours(self):
		"""Set default 9-5 working hours Monday-Friday"""
		default_hours = {
			"monday": {"enabled": True, "start": "09:00", "end": "17:00"},
			"tuesday": {"enabled": True, "start": "09:00", "end": "17:00"},
			"wednesday": {"enabled": True, "start": "09:00", "end": "17:00"},
			"thursday": {"enabled": True, "start": "09:00", "end": "17:00"},
			"friday": {"enabled": True, "start": "09:00", "end": "17:00"},
			"saturday": {"enabled": False, "start": "", "end": ""},
			"sunday": {"enabled": False, "start": "", "end": ""}
		}
		
		self.working_hours_json = json.dumps(default_hours, indent=2)
	
	def validate_working_hours(self):
		"""Validate working hours JSON structure"""
		if not self.working_hours_json:
			return
		
		try:
			hours = json.loads(self.working_hours_json)
		except json.JSONDecodeError:
			frappe.throw("Working Hours JSON is not valid. Please check the format.")
		
		# Validate structure
		required_days = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
		
		for day in required_days:
			if day not in hours:
				frappe.throw(f"Working hours missing for {day}")
			
			if not isinstance(hours[day], dict):
				frappe.throw(f"Working hours for {day} must be an object")
			
			if "enabled" not in hours[day]:
				frappe.throw(f"'enabled' field missing for {day}")
			
			# If enabled, validate start and end times
			if hours[day].get("enabled"):
				if not hours[day].get("start") or not hours[day].get("end"):
					frappe.throw(f"Start and end times required for {day} when enabled")