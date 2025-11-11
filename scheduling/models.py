from django.db import models

class Booking(models.Model):
    date = models.CharField(max_length=10)  # 'YYYY-MM-DD'
    start_time = models.CharField(max_length=5)  # 'HH:MM'
    end_time = models.CharField(max_length=5)    # 'HH:MM'
    appointment_type = models.CharField(max_length=32)

    patient_name = models.CharField(max_length=128)
    patient_email = models.EmailField()
    patient_phone = models.CharField(max_length=32)
    reason = models.CharField(max_length=256, blank=True)

    confirmation_code = models.CharField(max_length=16, default="", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["date"]),
        ]

    def __str__(self):
        return f"{self.date} {self.start_time}-{self.end_time} {self.appointment_type}"
