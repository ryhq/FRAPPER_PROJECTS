# Availability Rule

## What is Availability Rule?

**Availability Rule** defines the **booking constraints and preferences** for a user. It's like setting the "rules of the game" for when and how people can book meetings with you.

Think of it as your personal booking policy that says:
- "People need to give me at least 2 hours notice"
- "They can't book more than 60 days in advance"
- "I don't want more than 8 meetings per day"
- "Give me 15 minutes between meetings to breathe"

---

## Attribute Explanations

### 1. **Buffer Times**

```python
buffer_time_before: 15  # minutes
buffer_time_after: 15   # minutes
```

**Use Case**: You don't want back-to-back meetings. You need time to:
- Prepare before the meeting
- Take notes/wrap up after
- Use the bathroom, grab coffee, etc.

**Example**:
- Meeting is scheduled for 2:00 PM - 2:30 PM
- With 15 min buffer before: No booking allowed from 1:45-2:00 PM
- With 15 min buffer after: No booking allowed from 2:30-2:45 PM
- So effectively, the 30-min meeting blocks 1:45 PM - 2:45 PM (1 hour total)

---

### 2. **Max Bookings Per Day/Week**

```python
max_bookings_per_day: 8
max_bookings_per_week: 40
```

**Use Case**: Prevent burnout! Limit how many meetings you can have.

**Example**:
- You're a consultant who can handle max 8 client calls per day
- Once you hit 8 bookings for a day, that day becomes unavailable
- Same for the week - after 40 bookings, the rest of the week closes

**Why separate limits?**
- Daily: Prevents crazy days (like 20 meetings in one day)
- Weekly: Ensures overall workload balance

---

### 3. **Minimum Notice Hours**

```python
min_notice_hours: 2
```

**Use Case**: Prevent last-minute bookings that disrupt your schedule.

**Example**:
- It's 2:00 PM now
- Someone wants to book at 3:00 PM (1 hour away)
- BLOCKED! They need at least 2 hours notice
- They can only book from 4:00 PM onwards

**Real scenarios**:
- Sales team: `min_notice_hours: 24` (need a day to prepare)
- Support team: `min_notice_hours: 1` (can handle quick calls)
- Doctor: `min_notice_hours: 48` (need time to review patient history)

---

### 4. **Maximum Days in Advance**

```python
max_days_advance: 60
```

**Use Case**: Don't let people book too far into the future when your schedule might change.

**Example**:
- Today is January 1st
- Someone wants to book for May 1st (4 months away)
- BLOCKED! You only allow bookings up to 60 days ahead
- They can book until March 2nd at most

**Why limit this?**
- Your availability might change (vacation, job change, etc.)
- Reduces no-shows (people forget meetings scheduled too far ahead)
- You might change your services/pricing

---

### 5. **Date Overrides**

This is the most powerful feature! It lets you say:
**"On specific dates, my normal rules don't apply"**

#### Example Scenarios:

**Scenario 1: Short workday**
```python
{
    "date": "2025-12-24",  # Christmas Eve
    "available": True,
    "custom_hours_start": "09:00",
    "custom_hours_end": "13:00",  # Only morning
    "reason": "Half day before Christmas"
}
```

**Scenario 2: Day off**
```python
{
    "date": "2025-12-25",  # Christmas
    "available": False,
    "reason": "Christmas Day - Office Closed"
}
```

**Scenario 3: Extended hours**
```python
{
    "date": "2025-11-30",  # End of month
    "available": True,
    "custom_hours_start": "08:00",
    "custom_hours_end": "20:00",  # Work late to close deals
    "reason": "Extended hours for month-end"
}
```

---

## Real-World Example: Consultant's Availability Rule

```python
{
    "rule_name": "John's Consulting Availability",
    "user": "john@consulting.com",
    
    # Need prep time between clients
    "buffer_time_before": 15,
    "buffer_time_after": 15,
    
    # Max 6 client calls per day (exhausting work!)
    "max_bookings_per_day": 6,
    "max_bookings_per_week": 25,
    
    # Need 24 hours to prepare for consultations
    "min_notice_hours": 24,
    
    # Only book 90 days ahead (schedule changes often)
    "max_days_advance": 90,
    
    "date_overrides": [
        {
            "date": "2025-12-24",
            "available": False,
            "reason": "Christmas Eve - Family Time"
        },
        {
            "date": "2025-11-28",  # Day before vacation
            "available": True,
            "custom_hours_start": "09:00",
            "custom_hours_end": "15:00",
            "reason": "Leaving early for vacation"
        }
    ]
}
```

---

## How It All Works Together

**Scenario**: Someone tries to book with John on November 28, 2025 at 4:00 PM

**System checks:**
1. ✅ Date is within 90 days? Yes
2. ✅ More than 24 hours notice? (assuming yes)
3. ✅ Less than 6 bookings that day? (assuming yes)
4. ✅ Less than 25 bookings that week? (assuming yes)
5. ❌ **Date override says only available until 3:00 PM!**

**Result**: Booking **BLOCKED** - 4:00 PM slot not available on this special day

---

## Why This Is Powerful

**Without Availability Rules**: 
- You'd manually check every booking request
- People could book at inconvenient times
- You'd get burned out from too many meetings
- Last-minute bookings would disrupt your day

**With Availability Rules**:
- System automatically enforces your preferences
- Your calendar respects your boundaries
- Clients still get flexible booking (within your rules)
- You stay sane and productive!

---

## Summary Table

| Attribute | Purpose | Example Value | Real Use |
|-----------|---------|---------------|----------|
| `buffer_time_before` | Prep time before meeting | 15 min | Review notes, set up |
| `buffer_time_after` | Cool-down after meeting | 15 min | Write notes, break |
| `max_bookings_per_day` | Daily meeting limit | 8 | Prevent exhausting days |
| `max_bookings_per_week` | Weekly meeting limit | 40 | Overall workload balance |
| `min_notice_hours` | Advance booking required | 24 hours | Time to prepare |
| `max_days_advance` | How far ahead can book | 60 days | Schedule flexibility |
| `date_overrides` | Special day rules | Vacation, short days | Handle exceptions |

---

**Does this make sense now?** The Availability Rule is essentially your "booking policy" that automatically protects your time and sanity! 
