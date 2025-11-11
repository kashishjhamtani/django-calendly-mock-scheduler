from django.core.management.base import BaseCommand
from scheduling.models import Booking

class Command(BaseCommand):
    help = "Seed example bookings"

    def handle(self, *args, **kwargs):
        Booking.objects.all().delete()  # clear old

        sample = [
            ("2025-11-12", "10:00", "consultation", "Alice"),
            ("2025-11-12", "14:00", "followup", "Raj"),
        ]

        for date, start, appt, name in sample:
            from scheduling.constants import APPOINTMENT_TYPES
            from scheduling.utils import parse_hhmm, add_minutes

            dur = APPOINTMENT_TYPES[appt]
            end = add_minutes(parse_hhmm(start), dur)

            Booking.objects.create(
                date=date,
                start_time=start,
                end_time=end.strftime("%H:%M"),
                appointment_type=appt,
                patient_name=name,
                patient_email=f"{name.lower()}@test.com",
                patient_phone="9999999999",
                reason="demo",
                confirmation_code="SEED01"
            )

        self.stdout.write(self.style.SUCCESS("✅ Sample bookings created"))
