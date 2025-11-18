# -*- coding: utf-8 -*-
# Booking management API

import frappe
from frappe import _
from frappe.utils import now_datetime, get_datetime
import secrets
import json

@frappe.whitelist(allow_guest=True, methods=["POST"])
def create_booking(booking_data):
	"""
	Create a new booking from public booking page
	Rate limited: 10 requests per hour per IP
	"""
	# Parse booking data if it's a string
	if isinstance(booking_data, str):
		booking_data = json.loads(booking_data)
	
	# Rate limiting check
	ip_address = frappe.local.request_ip if hasattr(frappe.local, 'request_ip') else "unknown"
	
	if not check_rate_limit(ip_address):
		frappe.throw(_("Too many booking attempts. Please try again later."))
	
	# Validate required fields
	required_fields = [
		"user_slug",
		"meeting_type_slug",
		"invitee_name",
		"invitee_email",
		"scheduled_date",
		"scheduled_start_time"
	]
	
	for field in required_fields:
		if not booking_data.get(field):
			frappe.throw(_(f"Missing required field: {field}"))
	
	# Get user from slug
	user = frappe.db.get_value(
		"Calendar User Settings",
		{"public_slug": booking_data["user_slug"]},
		"user"
	)
	
	if not user:
		frappe.throw(_("User not found"))
	
	# Get meeting type
	meeting_type = frappe.db.get_value(
		"Meeting Type",
		{"slug": booking_data["meeting_type_slug"], "user": user},
		"name"
	)
	
	if not meeting_type:
		frappe.throw(_("Meeting type not found"))
	
	# Create booking
	booking = frappe.get_doc({
		"doctype": "Meeting Booking",
		"meeting_type": meeting_type,
		"host_user": user,
		"invitee_name": booking_data["invitee_name"],
		"invitee_email": booking_data["invitee_email"],
		"invitee_phone": booking_data.get("invitee_phone"),
		"invitee_timezone": booking_data.get("invitee_timezone"),
		"scheduled_date": booking_data["scheduled_date"],
		"scheduled_start_time": booking_data["scheduled_start_time"],
		"notes": booking_data.get("notes"),
		"custom_answers": json.dumps(booking_data.get("custom_answers", {})),
		"status": "Confirmed"  # Auto-confirm or "Pending" based on meeting type
	})
	
	# Insert will trigger all validations including conflict detection
	booking.insert(ignore_permissions=True)
	frappe.db.commit()
	
	# Generate public URLs for reschedule/cancel
	site_url = frappe.utils.get_url()
	reschedule_url = f"{site_url}/reschedule/{booking.reschedule_token}"
	cancel_url = f"{site_url}/cancel/{booking.cancel_token}"
	
	return {
		"success": True,
		"booking_id": booking.name,
		"scheduled_date": str(booking.scheduled_date),
		"scheduled_start_time": str(booking.scheduled_start_time),
		"scheduled_end_time": str(booking.scheduled_end_time),
		"status": booking.status,
		"reschedule_url": reschedule_url,
		"cancel_url": cancel_url,
		"meeting_link": booking.meeting_link
	}

def check_rate_limit(ip_address, limit=10, window_hours=1):
	"""Check if IP has exceeded rate limit"""
	# Count bookings from this IP in the last hour
	from datetime import timedelta
	
	cutoff_time = now_datetime() - timedelta(hours=window_hours)
	
	count = frappe.db.count(
		"Meeting Booking",
		filters={
			"created_from_ip": ip_address,
			"creation": [">", cutoff_time]
		}
	)
	
	return count < limit

@frappe.whitelist()
def update_booking(booking_id, **kwargs):
	"""Update booking (internal use - requires authentication)"""
	booking = frappe.get_doc("Meeting Booking", booking_id)
	
	# Update allowed fields
	allowed_fields = ["scheduled_date", "scheduled_start_time", "assigned_to", "status", "notes"]
	
	for field, value in kwargs.items():
		if field in allowed_fields:
			booking.set(field, value)
	
	booking.save()
	frappe.db.commit()
	
	return {
		"success": True,
		"booking_id": booking.name,
		"message": "Booking updated successfully"
	}

@frappe.whitelist()
def cancel_booking(booking_id, reason=None, cancelled_by="Host"):
	"""Cancel a booking (internal use)"""
	booking = frappe.get_doc("Meeting Booking", booking_id)
	
	booking.status = "Cancelled"
	booking.cancellation_reason = reason or "User Cancelled"
	booking.cancelled_by = cancelled_by
	
	booking.save()
	frappe.db.commit()
	
	# TODO: Send cancellation emails (Phase 2.4)
	
	return {
		"success": True,
		"booking_id": booking.name,
		"message": "Booking cancelled successfully"
	}

@frappe.whitelist(allow_guest=True, methods=["POST"])
def reschedule_booking_public(token, new_date, new_time):
	"""Reschedule booking using public token"""
	# Find booking by reschedule token
	booking_name = frappe.db.get_value(
		"Meeting Booking",
		{"reschedule_token": token},
		"name"
	)
	
	if not booking_name:
		frappe.throw(_("Invalid or expired reschedule link"))
	
	booking = frappe.get_doc("Meeting Booking", booking_name)
	
	# Store old datetime for history
	old_datetime = f"{booking.scheduled_date} {booking.scheduled_start_time}"
	
	# Update booking
	booking.scheduled_date = new_date
	booking.scheduled_start_time = new_time
	# End time will be recalculated in validate()
	
	booking.save(ignore_permissions=True)
	frappe.db.commit()
	
	# TODO: Send reschedule confirmation emails (Phase 2.4)
	
	return {
		"success": True,
		"booking_id": booking.name,
		"message": "Booking rescheduled successfully",
		"new_date": str(booking.scheduled_date),
		"new_start_time": str(booking.scheduled_start_time),
		"new_end_time": str(booking.scheduled_end_time)
	}

@frappe.whitelist(allow_guest=True, methods=["POST"])
def cancel_booking_public(token, reason=None):
	"""Cancel booking using public token"""
	# Find booking by cancel token
	booking_name = frappe.db.get_value(
		"Meeting Booking",
		{"cancel_token": token},
		"name"
	)
	
	if not booking_name:
		frappe.throw(_("Invalid or expired cancellation link"))
	
	booking = frappe.get_doc("Meeting Booking", booking_name)
	
	booking.status = "Cancelled"
	booking.cancellation_reason = reason or "Cancelled by invitee"
	booking.cancelled_by = "Invitee"
	
	booking.save(ignore_permissions=True)
	frappe.db.commit()
	
	# TODO: Send cancellation confirmation emails (Phase 2.4)
	
	return {
		"success": True,
		"booking_id": booking.name,
		"message": "Booking cancelled successfully"
	}

@frappe.whitelist()
def reassign_booking(booking_id, new_user):
	"""Reassign booking to different team member"""
	booking = frappe.get_doc("Meeting Booking", booking_id)
	
	old_user = booking.assigned_to
	booking.assigned_to = new_user
	
	booking.save()
	frappe.db.commit()
	
	# TODO: Send reassignment notifications (Phase 2.4)
	
	return {
		"success": True,
		"booking_id": booking.name,
		"message": f"Booking reassigned from {old_user} to {new_user}"
	}
