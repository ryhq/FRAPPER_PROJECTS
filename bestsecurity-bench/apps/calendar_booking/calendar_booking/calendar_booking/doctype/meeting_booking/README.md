# Meeting Booking

## What is Meeting Booking?

**Meeting Booking** is the actual appointment/meeting record. When someone books a time slot with you, this is what gets created. Think of it as a "confirmed reservation" in your calendar.

---

## Core Attributes Explained

### 1. **Booking Identification**

```python
booking_id: "BOOK-2025-00005"  # Auto-generated
name: "BOOK-2025-00005"        # Same as booking_id (primary key)
```

**Use Case**: 
- Professional reference number for communications
- "Your booking reference is BOOK-2025-00005"
- Easy to search and reference in emails/support

**Auto-naming format**: `BOOK-{YYYY}-{#####}`
- `BOOK` - Prefix
- `2025` - Year
- `00005` - Sequential number (resets each year)

---

### 2. **Meeting Type Link**

```python
meeting_type: "30-min-intro-call"
```

**Use Case**: Which type of meeting is this?
- Links to the Meeting Type DocType
- Inherits duration, location settings, color, etc.
- Allows you to have different meeting configurations

**Example Scenario**:
- You offer: "Quick Chat" (15 min), "Consultation" (60 min), "Workshop" (2 hours)
- Client books "Consultation"
- System knows: 60 minutes, $50 price, requires prep time

---

### 3. **Host & Assignment**

```python
host_user: "john@company.com"      # Original owner
assigned_to: "john@company.com"    # Currently responsible
```

**Use Case**: Team flexibility and reassignment

**Scenario 1 - Solo user**:
```python
host_user: "john@company.com"
assigned_to: "john@company.com"  # Same person
```

**Scenario 2 - Team with round-robin**:
```python
host_user: "sales@company.com"    # General sales email
assigned_to: "alice@company.com"  # Assigned to Alice this time
```

**Scenario 3 - Reassignment (drag-and-drop)**:
```python
# Original booking
host_user: "john@company.com"
assigned_to: "john@company.com"

# John is sick, manager reassigns to Sarah
host_user: "john@company.com"      # Stays the same
assigned_to: "sarah@company.com"   # Changed!
```

**Why separate fields?**
- `host_user`: Tracks who "owns" the meeting type
- `assigned_to`: Who actually handles THIS booking
- Enables delegation, team coverage, workload balancing

---

### 4. **Invitee Information**

```python
invitee_name: "Jane Doe"
invitee_email: "jane.doe@client.com"
invitee_phone: "+4512345678"
invitee_timezone: "America/New_York"
```

**Use Case**: Who's booking the meeting?

**Why capture timezone?**
```
Client in New York books: "2:00 PM" (their time)
System stores: 19:00:00 UTC
Host in Copenhagen sees: "8:00 PM" (their time)
Confirmation email to client: "Your meeting is at 2:00 PM EST"
Confirmation email to host: "Your meeting is at 20:00 CET"
```

**Validation**: Email must be valid format (checked by regex)

**Real Scenario**:
- Jane in NYC (EST, UTC-5) books at "2:00 PM"
- John in Copenhagen (CET, UTC+1) sees "20:00" (8 PM)
- System prevents confusion by tracking both timezones

---

### 5. **Schedule Information**

```python
scheduled_date: "2025-11-27"
scheduled_start_time: "14:00:00"
scheduled_end_time: "14:30:00"
```

**Use Case**: When is the meeting?

**Auto-calculation**:
```python
# You provide:
scheduled_date: "2025-11-27"
scheduled_start_time: "14:00:00"
meeting_type: "30-min-intro-call"  # Has duration: 30

# System calculates:
scheduled_end_time: "14:30:00"  # Automatically!
```

**Validations**:
1. **End must be after start**:
   ```python
   # ❌ Invalid
   start: "15:00:00"
   end: "14:00:00"  # Before start!
   ```

2. **Cannot book in the past**:
   ```python
   # Today is Nov 17, 2025
   scheduled_date: "2025-11-16"  # ❌ Yesterday!
   ```

3. **Warning for very short/long meetings**:
   ```python
   # ⚠️ Warning
   duration: 3 minutes  # Too short?
   duration: 10 hours   # Too long?
   ```

---

### 6. **Status Management**

```python
status: "Pending"  # or Confirmed, Cancelled, Completed, No-show
status_color: "yellow"  # Visual indicator
```

**Status Lifecycle**:

```
1. PENDING (Yellow)
   ↓ (Manual approval or auto-confirm)
2. CONFIRMED (Green)
   ↓ (Meeting happens)
3. COMPLETED (Green)

OR

2. CONFIRMED (Green)
   ↓ (Someone cancels)
3. CANCELLED (Red)

OR

2. CONFIRMED (Green)
   ↓ (Invitee doesn't show up)
3. NO-SHOW (Red)
```

**Use Cases**:

**Scenario 1 - Auto-confirm**:
```python
# Meeting Type has: requires_approval = False
# Booking created → status = "Confirmed" immediately
```

**Scenario 2 - Manual approval**:
```python
# Meeting Type has: requires_approval = True
# Booking created → status = "Pending"
# Host reviews → status = "Confirmed" or "Cancelled"
```

**Scenario 3 - No-show tracking**:
```python
# Meeting time passes, invitee doesn't show
# Host clicks "Mark as No-show" → status = "No-show"
# System tracks no-show rate for analytics
```

---

### 7. **Location & Meeting Details**

```python
location_details: "Join via Zoom: https://zoom.us/j/123456789"
meeting_link: "https://zoom.us/j/123456789"
```

**Use Case**: Where/how to join?

**Auto-generation examples**:
```python
# Meeting Type: location_type = "Video", video_platform = "Zoom"
# System generates:
meeting_link: "https://zoom.us/j/auto-generated-id"
location_details: "Join via Zoom link above"

# Meeting Type: location_type = "Phone"
location_details: "Host will call you at +4512345678"

# Meeting Type: location_type = "Physical"
location_details: "123 Main Street, Copenhagen, Denmark"
```

---

### 8. **Notes & Custom Answers**

```python
notes: "Please bring your laptop. We'll do a live demo."

custom_answers: {
    "What's your main challenge?": "Need help with SEO",
    "Company size?": "10-50 employees",
    "Budget range?": "$1000-5000"
}
```

**Use Case**: Capture additional information

**Scenario - Sales consultation**:
```python
# Meeting Type has custom questions:
# 1. "What's your biggest challenge?"
# 2. "What's your budget?"
# 3. "When do you need this solved?"

# Invitee answers during booking:
custom_answers: {
    "What's your biggest challenge?": "Website gets no traffic",
    "What's your budget?": "$5,000/month",
    "When do you need this solved?": "ASAP - launching in 2 months"
}

# Host sees this BEFORE the meeting → can prepare!
```

---

### 9. **Cancellation Tracking**

```python
cancellation_reason: "User Cancelled"  # or No-show, Rescheduled, Other
cancellation_notes: "Client had emergency, wants to reschedule"
cancelled_by: "Invitee"  # or Host
```

**Use Cases**:

**Scenario 1 - Client cancels**:
```python
status: "Cancelled"
cancelled_by: "Invitee"
cancellation_reason: "User Cancelled"
cancellation_notes: "Family emergency"
```

**Scenario 2 - You cancel**:
```python
status: "Cancelled"
cancelled_by: "Host"
cancellation_reason: "Other"
cancellation_notes: "Double-booked, offered alternative time"
```

**Analytics value**:
- Track cancellation rates
- Identify patterns (e.g., always cancel 30-min calls?)
- Improve scheduling policies

---

### 10. **Security Tokens**

```python
reschedule_token: "xF7kL9mP3nR2vW8aQ5bY..."  # 32 characters
cancel_token: "bN4zC6jH8tK1wM9xV2pL..."      # 32 characters
```

**Use Case**: Secure public actions without login

**How it works**:

1. **Booking created** → Generate random tokens
2. **Confirmation email sent**:
   ```
   Reschedule: https://bs-infra.dk/reschedule/xF7kL9mP3nR2vW8aQ5bY
   Cancel: https://bs-infra.dk/cancel/bN4zC6jH8tK1wM9xV2pL
   ```

3. **Client clicks link** → No login required, token validates identity

**Security features**:
- 32-character random tokens (billions of combinations)
- Can't guess other people's tokens
- One-time use (optional)
- Expire after 30 days (optional)

**Without tokens (bad)**:
```
❌ Cancel: https://bs-infra.dk/cancel/BOOK-2025-00005
   ↑ Anyone who knows booking ID can cancel!
```

**With tokens (good)**:
```
✅ Cancel: https://bs-infra.dk/cancel/bN4zC6jH8tK1wM9xV2pL
   ↑ Only person with this token can cancel
```

---

### 11. **IP Address & Spam Prevention**

```python
created_from_ip: "197.250.51.151"
```

**Use Case**: Prevent spam bookings

**Scenarios**:

**Scenario 1 - Spam detection**:
```python
# Check: Same IP booked 20 times today?
ip_count = frappe.db.count("Meeting Booking", {
    "created_from_ip": "123.45.67.89",
    "creation": [">=", today]
})

if ip_count > 10:
    frappe.throw("Too many bookings from this IP. Please contact support.")
```

**Scenario 2 - Geographic insights**:
```python
# Most bookings from which country?
# Helps decide: Should I offer meetings in their timezone?
```

**Scenario 3 - Fraud investigation**:
```python
# If someone reports: "I didn't book this!"
# Check IP: Was it their usual location?
```

---

### 12. **Notification Flags**

```python
reminder_sent: True
confirmation_sent: True
```

**Use Case**: Track which emails were sent

**Prevents duplicates**:
```python
# Scheduled job runs every hour
for booking in upcoming_bookings:
    if not booking.reminder_sent and hours_until_meeting == 24:
        send_reminder_email(booking)
        booking.reminder_sent = True
        booking.save()
```

**Without flags**:
```
❌ Every hour: "Is it 24h before? Send reminder!"
   → Client gets 24 reminders! 
```

**With flags**:
```
✅ First time: "Is it 24h before AND reminder_sent=False? Send!"
   → Client gets 1 reminder exactly
```

---

### 13. **Booking History (Child Table)**

```python
booking_history: [
    {
        "action": "Created",
        "action_by": "System",
        "action_datetime": "2025-11-17 14:30:00",
        "notes": ""
    },
    {
        "action": "Confirmed",
        "action_by": "Host",
        "action_datetime": "2025-11-17 14:35:00",
        "notes": "Approved after reviewing invitee info"
    },
    {
        "action": "Rescheduled",
        "action_by": "Invitee",
        "action_datetime": "2025-11-20 09:15:00",
        "old_datetime": "2025-11-25 14:00:00",
        "new_datetime": "2025-11-26 10:00:00",
        "notes": "Client requested later time"
    }
]
```

**Use Case**: Complete audit trail

**Why this matters**:

**Scenario - Dispute resolution**:
```
Client: "I never cancelled this meeting!"
You check history:
  2025-11-17 14:30 - Created by System
  2025-11-17 14:35 - Confirmed by Host
  2025-11-20 09:15 - Cancelled by Invitee
  IP: 123.45.67.89 (client's office)
```

**Scenario - Performance tracking**:
```
Question: How often do clients reschedule?
Answer: Count "Rescheduled" actions across all bookings
Result: 15% reschedule rate → Maybe offer more flexible scheduling
```

---

## Validations Explained

### 1. **Email Validation**

```python
invitee_email: "invalid-email"  # ❌ Rejected

Regex: r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
```

**Valid**:
- `john@example.com` ✅
- `jane.doe+tag@company.co.uk` ✅

**Invalid**:
- `not-an-email` ❌
- `missing@domain` ❌
- `@nodomain.com` ❌

---

### 2. **Time Validation**

```python
# ❌ Invalid: End before start
scheduled_start_time: "15:00"
scheduled_end_time: "14:00"
Error: "End time must be after start time"

# ⚠️ Warning: Very short
duration: 3 minutes
Warning: "Meeting is only 3 minutes"

# ⚠️ Warning: Very long  
duration: 10 hours
Warning: "Meeting is 10 hours. Confirm?"
```

---

### 3. **Past Date Prevention**

```python
# Today: 2025-11-17
scheduled_date: "2025-11-16"  # ❌ Yesterday
Error: "Cannot book meetings in the past"
```

**Why needed?**
- Prevents accidental past bookings
- Prevents system abuse (creating fake historical data)

---

### 4. **Booking Window Validation**

Uses Availability Rule to enforce policies:

```python
# Availability Rule says:
min_notice_hours: 24
max_days_advance: 60

# ❌ Invalid: Too soon
Current time: Nov 17, 2025 14:00
Booking for: Nov 17, 2025 16:00  # Only 2 hours notice
Error: "Requires at least 24 hours notice"

# ❌ Invalid: Too far
Current time: Nov 17, 2025
Booking for: Feb 20, 2026  # 95 days away
Error: "Can only book up to 60 days in advance"
```

---

### 5. **Conflict Detection**

**The Most Complex Validation!**

```python
# Existing booking:
BOOK-001: Nov 27, 2025  14:00-14:30  (Alice)

# Try to book (overlaps):
New: Nov 27, 2025  14:15-14:45
❌ Error: "Conflicts with BOOK-001 (Alice) 14:00-14:30"

# Try to book (exact same time):
New: Nov 27, 2025  14:00-14:30
❌ Error: "Conflicts with BOOK-001"

# Try to book (encompasses existing):
New: Nov 27, 2025  13:45-14:45
❌ Error: "Conflicts with BOOK-001"

# Try to book (adjacent - OK!):
New: Nov 27, 2025  14:30-15:00
✅ Success: No conflict (starts exactly when other ends)
```

**SQL Query Logic**:
```sql
-- Finds overlaps using interval intersection
WHERE (
    new_start < existing_end 
    AND new_end > existing_start
)
```

**Overlap scenarios**:
```
Scenario 1: New starts during existing
  Existing: |-------|
  New:          |-------|
  
Scenario 2: New ends during existing  
  Existing:     |-------|
  New:      |-------|

Scenario 3: New encompasses existing
  Existing:   |---|
  New:      |---------|

Scenario 4: Existing encompasses new
  Existing: |---------|
  New:        |---|
```

**All caught by the same condition!**

---

### 6. **Auto End Time Calculation**

```python
# You provide:
meeting_type: "30-min-call"  # Has duration: 30
scheduled_start_time: "14:00:00"

# System calculates:
scheduled_end_time: "14:30:00"

# If you manually provide end time:
scheduled_end_time: "14:45:00"  # 45 minutes
# System keeps your manual value (doesn't override)
```

**Why auto-calculate?**
- Less data entry for users
- Consistency (duration always matches meeting type)
- Prevents errors (calculating 30 min from 14:00)

---

### 7. **Assigned User Default**

```python
# You provide:
host_user: "john@company.com"
# Don't provide assigned_to

# System sets:
assigned_to: "john@company.com"  # Defaults to host

# Why?
# - Most bookings: host handles their own meeting
# - Can be changed later for reassignment
# - Ensures assigned_to is never empty
```

---

## Real-World Complete Example

Let's walk through a complete booking scenario:

### Step 1: Client Books

**Client action**: Visits `https://bs-infra.dk/book/john-doe/consultation`

**Form filled**:
```python
invitee_name: "Sarah Johnson"
invitee_email: "sarah@startup.com"
invitee_phone: "+1-555-0123"
invitee_timezone: "America/New_York"
scheduled_date: "2025-12-01"
scheduled_start_time: "14:00"  # 2 PM EST (client's time)
notes: "Need help with our marketing strategy"
custom_answers: {
    "Company size?": "5 employees",
    "Monthly budget?": "$3,000",
    "Biggest challenge?": "No leads from website"
}
```

### Step 2: System Validates

```python
✅ Email valid: "sarah@startup.com"
✅ Date in future: Dec 1 > Nov 17
✅ Notice sufficient: 14 days > 24 hours minimum
✅ Within window: 14 days < 60 days maximum
✅ Time calculation: 14:00 + 60min = 15:00
✅ No conflicts: Dec 1 14:00-15:00 slot is free
✅ Tokens generated: reschedule_token, cancel_token
✅ IP captured: 203.0.113.45 (Sarah's office)
```

### Step 3: Booking Created

```python
{
    "name": "BOOK-2025-00042",
    "meeting_type": "consultation",
    "host_user": "john@company.com",
    "assigned_to": "john@company.com",
    "invitee_name": "Sarah Johnson",
    "invitee_email": "sarah@startup.com",
    "invitee_phone": "+1-555-0123",
    "invitee_timezone": "America/New_York",
    "scheduled_date": "2025-12-01",
    "scheduled_start_time": "14:00:00",  # Actually 19:00 UTC
    "scheduled_end_time": "15:00:00",     # Actually 20:00 UTC
    "status": "Confirmed",
    "location_details": "Zoom meeting",
    "meeting_link": "https://zoom.us/j/987654321",
    "notes": "Need help with marketing strategy",
    "custom_answers": "{...}",
    "reschedule_token": "x7K9mP2nR5vW...",
    "cancel_token": "b3zC8jH1tK4w...",
    "created_from_ip": "203.0.113.45",
    "confirmation_sent": false,
    "reminder_sent": false,
    "booking_history": [
        {
            "action": "Created",
            "action_by": "System",
            "action_datetime": "2025-11-17 14:30:00"
        }
    ]
}
```

### Step 4: Emails Sent

**To Sarah (client)**:
```
Subject: Your consultation is confirmed!

Hi Sarah,

Your 60-minute consultation with John Doe is confirmed:

📅 Sunday, December 1, 2025
⏰ 2:00 PM - 3:00 PM (EST - your time)
📍 Zoom: https://zoom.us/j/987654321

Your notes: "Need help with marketing strategy"

Need to change the time?
Reschedule: https://bs-infra.dk/reschedule/x7K9mP2nR5vW...
Cancel: https://bs-infra.dk/cancel/b3zC8jH1tK4w...

Looking forward to meeting you!
```

**To John (host)**:
```
Subject: New booking: Sarah Johnson

New consultation booked:

Client: Sarah Johnson (sarah@startup.com)
Date: Dec 1, 2025  19:00-20:00 (CET - your time)
Note: Need help with marketing strategy

Pre-meeting info:
- Company: 5 employees
- Budget: $3,000/month  
- Challenge: No leads from website

Meeting link: https://zoom.us/j/987654321
```

### Step 5: System Automation

**24 hours before (Nov 30, 19:00 UTC)**:
```python
# Automated job checks:
if hours_until_meeting == 24 and not reminder_sent:
    send_reminder_email(booking)
    booking.reminder_sent = True
```

**1 hour before (Dec 1, 18:00 UTC)**:
```python
# Final reminder with join link
```

**After meeting (Dec 1, 20:00 UTC)**:
```python
# John marks as completed
booking.status = "Completed"
booking.add_history_entry("Completed", "Host")

# Optional: Send feedback survey to Sarah
```

---

## Summary: Why These Validations Matter

| Validation | Prevents | Real Impact |
|------------|----------|-------------|
| **Email** | Typos, fake emails | Ensures you can contact client |
| **Past dates** | Mistakes, fake data | Keeps calendar accurate |
| **Time logic** | End before start | Prevents impossible bookings |
| **Conflicts** | Double-booking | You're not in 2 places at once |
| **Booking window** | Last-minute chaos | Gives you prep time |
| **Tokens** | Unauthorized changes | Only booker can reschedule/cancel |
| **IP tracking** | Spam bots | Prevents abuse |
| **History** | Disputes | Proof of what happened when |

---