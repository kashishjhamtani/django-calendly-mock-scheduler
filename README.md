# Medical Appointment Scheduling API (Calendly-Style Mock) — Django + DRF

This project implements a backend scheduling system similar to Calendly, tailored for a medical clinic use case. It fulfills the requirement for "Core Feature Requirement — Option 1 (Calendly Integration)" from the assessment brief.

The system allows users to:

- View available appointment slots for a given date and appointment type
- See booked vs free slots
- Book a time slot
- Prevent overlapping appointments
- Support multiple appointment types with different durations

This is a backend-only mock implementation and does not use the real Calendly API.

---

## Features

- Django + Django REST Framework based API
- Multiple appointment types (Consultation, Follow-up, Physical Exam, Specialist)
- Slot generation every 15 minutes between 09:00 and 17:00
- Automatic overlap detection to avoid double-booking
- Input validation via DRF serializers
- Django Admin panel to view bookings
- Unit tests for core functionality

---

## Business Rules

| Rule | Definition |
|------|-----------|
Clinic working hours | 09:00 – 17:00 |
Slot increment | 15 minutes |
Consultation | 30 minutes |
Follow-up | 15 minutes |
Physical exam | 45 minutes |
Specialist | 60 minutes |
Overlap allowed | No |
Time overlap logic | `(new_start < existing_end) AND (new_end > existing_start)` |

This approach ensures only valid and conflict-free time slots can be booked.

---


## Endpoints

### 1) Check Availability
`GET /api/calendly/availability?date=YYYY-MM-DD&appointment_type=<consultation|followup|physical|specialist>`

**Example**
```bash
curl "http://127.0.0.1:8000/api/calendly/availability?date=2025-11-12&appointment_type=consultation"
```

**Response**
```json
{
  "date": "2025-11-12",
  "appointment_type": "consultation",
  "slot_duration_minutes": 30,
  "available_slots": [
    {"start_time": "09:00", "end_time": "09:30", "available": true}
  ]
}
```

### 2) Book a Slot
`POST /api/calendly/book`

**Body**
```json
{
  "appointment_type": "consultation",
  "date": "2025-11-12",
  "start_time": "10:00",
  "patient": {
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-555-0100"
  },
  "reason": "Annual checkup"
}
```

**Response**
```json
{
  "booking_id": "APPT-2025-0001",
  "status": "confirmed",
  "confirmation_code": "ABC123",
  "details": {
    "appointment_type": "consultation",
    "date": "2025-11-12",
    "start_time": "10:00",
    "end_time": "10:30",
    "patient": { "name": "John Doe", "email": "john@example.com", "phone": "+1-555-0100" },
    "reason": "Annual checkup"
  }
}
```

## Business Rules
- Working hours: 09:00–17:00 (clinic timezone in `settings.TIME_ZONE`)
- Appointment types and durations:
  - consultation → 30 min
  - followup → 15 min
  - physical → 45 min
  - specialist → 60 min
- Slots are generated in 15-minute increments, and a slot is available if:
  - It fits entirely within working hours, and
  - It does not overlap any existing booking for that date.

## Run Locally

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\\Scripts\\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```

Now open:
- Availability: `GET http://127.0.0.1:8000/api/calendly/availability?date=2025-11-12&appointment_type=consultation`
- Booking: `POST http://127.0.0.1:8000/api/calendly/book` with JSON body

## Seed Some Sample Bookings (optional)
You can create a few bookings to test conflicts:
```bash
python manage.py shell <<'PY'
from scheduling.models import Booking
Booking.objects.create(date="2025-11-12", start_time="10:00", end_time="10:30", appointment_type="consultation",
                       patient_name="Alice", patient_email="alice@example.com", patient_phone="+91-111", reason="Test")
PY
```

## Design & Interview Talking Points
- **Slot generation**: Generate candidate start times in 15-min steps; compute end = start + duration; filter by working hours and conflict.
- **Conflict detection**: Check for time overlaps with existing bookings on that date: `(new_start < existing_end) and (new_end > existing_start)`
- **Extensibility**: Appointment types/durations centralized in `constants.py`. Replace SQLite with a real calendar later.
- **Validation**: Serializer-level validation for request shape; view-level checks for business rules and edge cases.
- **Error handling**: Clear JSON errors for invalid dates/times, unsupported appointment types, and non-working hours.

## Tests (basic)
```bash
python manage.py test
```

---