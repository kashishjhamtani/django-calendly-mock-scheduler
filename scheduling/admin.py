from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('date','start_time','end_time','appointment_type','patient_name','confirmation_code','created_at')
    list_filter = ('date','appointment_type')
    search_fields = ('patient_name','patient_email','patient_phone','confirmation_code')
