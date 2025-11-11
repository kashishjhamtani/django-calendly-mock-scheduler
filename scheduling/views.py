import random
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from .serializers import AvailabilityQuerySerializer, BookingRequestSerializer
from .constants import APPOINTMENT_TYPES
from .models import Booking
from .utils import parse_hhmm, time_to_hhmm, add_minutes, overlaps, valid_within_working_hours, generate_candidate_starts

@api_view(['GET'])
def availability_view(request):
    serializer = AvailabilityQuerySerializer(data=request.query_params)
    serializer.is_valid(raise_exception=True)
    date = serializer.validated_data['date']
    appt_type = serializer.validated_data['appointment_type']
    duration = APPOINTMENT_TYPES[appt_type]

    bookings = Booking.objects.filter(date=date)
    taken = []
    for b in bookings:
        b_start = parse_hhmm(b.start_time)
        b_end = parse_hhmm(b.end_time)
        taken.append((b_start, b_end))

    available_slots = []
    for start in generate_candidate_starts(duration):
        end = add_minutes(start, duration)
        if not valid_within_working_hours(start, end):
            continue
        conflict = any(overlaps(start, end, bs, be) for (bs, be) in taken)
        available_slots.append({
            "start_time": time_to_hhmm(start),
            "end_time": time_to_hhmm(end),
            "available": not conflict
        })

    actually_available = [s for s in available_slots if s["available"]]
    if not actually_available:
        return Response({
            "date": date,
            "appointment_type": appt_type,
            "slot_duration_minutes": duration,
            "available_slots": [],
            "message": "No available slots for the selected date and type."
        }, status=status.HTTP_200_OK)

    return Response({
        "date": date,
        "appointment_type": appt_type,
        "slot_duration_minutes": duration,
        "available_slots": available_slots
    }, status=status.HTTP_200_OK)

@api_view(['POST'])
def book_view(request):
    serializer = BookingRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data

    appt_type = data["appointment_type"]
    duration = APPOINTMENT_TYPES[appt_type]
    date = data["date"]
    start_t = parse_hhmm(data["start_time"])
    end_t = add_minutes(start_t, duration)

    if not valid_within_working_hours(start_t, end_t):
        return Response({"detail": "Requested time is outside clinic working hours."},
                        status=status.HTTP_400_BAD_REQUEST)

    for b in Booking.objects.filter(date=date):
        b_start = parse_hhmm(b.start_time)
        b_end = parse_hhmm(b.end_time)
        if overlaps(start_t, end_t, b_start, b_end):
            return Response({"detail": "Requested slot overlaps an existing booking."},
                            status=status.HTTP_409_CONFLICT)

    patient = data["patient"]
    booking = Booking.objects.create(
        date=date,
        start_time=data["start_time"],
        end_time=end_t.strftime("%H:%M"),
        appointment_type=appt_type,
        patient_name=patient["name"],
        patient_email=patient["email"],
        patient_phone=patient["phone"],
        reason=data.get("reason", ""),
        confirmation_code=_generate_code()
    )

    booking_id = f"APPT-{datetime.now().year}-{booking.id:04d}"
    response = {
        "booking_id": booking_id,
        "status": "confirmed",
        "confirmation_code": booking.confirmation_code,
        "details": {
            "appointment_type": appt_type,
            "date": date,
            "start_time": booking.start_time,
            "end_time": booking.end_time,
            "patient": {
                "name": booking.patient_name,
                "email": booking.patient_email,
                "phone": booking.patient_phone
            },
            "reason": booking.reason
        }
    }
    return Response(response, status=status.HTTP_201_CREATED)

def _generate_code():
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    import random
    return "".join(random.choice(alphabet) for _ in range(6))
