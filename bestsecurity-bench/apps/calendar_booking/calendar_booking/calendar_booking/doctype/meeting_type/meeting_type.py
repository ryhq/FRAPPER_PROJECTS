# Copyright (c) 2025, Rickson Enock and contributors
# For license information, please see license.txt

# import frappe
from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from frappe.utils import cstr
import re

class MeetingType(Document):
	def autoname(self):
		"""Set name to slug field value"""
		if not self.slug:
			self.slug = self.generate_slug_from_name()
		self.name = self.slug
	
	def validate(self):
		"""Validate meeting type fields"""
		self.validate_slug()
		self.validate_duration()
		self.validate_location_settings()
		self.validate_pricing()
		self.generate_booking_url()
	
	def generate_slug_from_name(self):
		"""Generate URL-friendly slug from meeting name"""
		if not self.meeting_name:
			frappe.throw("Meeting Name is required to generate slug")
		
		# Convert meeting_name to lowercase
		slug = self.meeting_name.lower()

		# Replace spaces with hyphens 
		slug = slug.replace(' ', '-')

		# Remove special characters, keep only alphanumeric and hyphens
		slug = re.sub(r'[^a-z0-9-]', '', slug)

		# Remove multiple consecutive hyphens
		slug = re.sub(r'-+', '-', slug)
		
		# Remove leading/trailing hyphens
		slug = slug.strip('-')

		# Ensure uniqueness by checking if slug already exists
		if frappe.db.exists("Meeting Type", slug) and slug != self.name:
			# Append number to make the slug unique
			counter = 1
			new_slug = f"{slug}-{counter}"
			while frappe.db.exists("Meeting Type", new_slug):
				counter += 1
				new_slug =  f"{slug}-{counter}"
			slug = new_slug
		
		return slug
	
	def validate_slug(self):
		"""Ensure the slug is URL-friendly"""
		if not self.slug:
			return
		
		# Check if slug contains only allowed characters
		if not re.match(r'^[a-z0-9-]+$', self.slug):
			frappe.throw(
				"Slug can only contain lowercase letters, numbers, and hyphens. "
				"Please use a URL-friendly format (e.g., '30-min-intro-call')"
			)

		# Check if slug starts or ends with hyphens
		if self.slug.startswith('-') or self.slug.endswith('-'):
			frappe.throw("Slug cannot start or end with a hyphen")
		
		# Check for multiple consecutive hyphens
		if '--' in self.slug:
			frappe.throw("Slug cannot contain multiple consecutive hyphens")
		
	def validate_duration(self):
		"""Ensure duration is positive and reasonable"""

		if not self.duration:
			frappe.throw("Duration is required")
		
		if self.duration <= 0:
			frappe.throw("Duration must be greater than 0 minutes")
		
		if self.duration >= 480:  # 8 hours
			frappe.msgprint(
				"Warning: Duration is longer than 8 hours. Please confirm this is correct.",
				indicator='orange',
				alert=True
			)
		
	def validate_location_settings(self):
		"""Validate location-related fields"""
		if self.location_type == "Video":
			if not self.video_platform or self.video_platform == "":
				frappe.throw("Video Platform is required when Location Type is 'Video'")
		
		if self.location_type == "Custom":
			if not self.custom_location or self.custom_location == "":
				frappe.throw("Custom Location is required when Location Type is 'Custom'")
		
		if self.location_type == "Physical":
			if not self.custom_location or self.custom_location == "":
				frappe.msgprint(
					"Consider adding a physical address in Custom Location field",
					indicator='blue',
					alert=True
				)
	
	def validate_pricing(self):
		"""Validate price and currency settings"""
		if self.price:
			if float(self.price) > 0:
				if not self.currency or self.currency == "":
					frappe.throw("Currency is required when Price is set")
	
	def validate_pricing(self):
		"""Validate price and currency settings"""
		if self.price and self.price > 0:
			if not self.currency:
				frappe.throw("Currency is required when Price is set")

	def generate_booking_url(self):
		"""Generate the public booking URL"""
		if not self.user or not self.slug:
			return
		
		# Get user's public slug from Calendar User Settings
		user_settings = frappe.get_value(
			"Calendar User Settings",
			{"user": self.user},
			"public_slug"
		)

		if not user_settings:
			# If user settings don't exist, use username as slug
			username = cstr(self.user)
			if '@' in username:
				user_slug = username.split('@')[0].lower().replace('.', '-')
			else:
				user_slug = username.lower().replace(' ', '-')
		else:
			user_slug = user_settings
		
		# Get site URL
		site_url = frappe.utils.get_url()
		
		# Generate full booking URL
		self.booking_url = f"{site_url}/book/{user_slug}/{self.slug}"
	
	def on_update(self):
		"""Actions after update"""
		# Update booking URL if slug or user changed
		self.generate_booking_url()