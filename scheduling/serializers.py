from rest_framework import serializers
from .constants import APPOINTMENT_TYPES

class AvailabilityQuerySerializer(serializers.Serializer):
    date = serializers.RegexField(regex=r'^\d{4}-\d{2}-\d{2}$')
    appointment_type = serializers.ChoiceField(choices=list(APPOINTMENT_TYPES.keys()))

class PatientSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=128)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=32)

class BookingRequestSerializer(serializers.Serializer):
    appointment_type = serializers.ChoiceField(choices=list(APPOINTMENT_TYPES.keys()))
    date = serializers.RegexField(regex=r'^\d{4}-\d{2}-\d{2}$')
    start_time = serializers.RegexField(regex=r'^\d{2}:\d{2}$')
    patient = PatientSerializer()
    reason = serializers.CharField(max_length=256, required=False, allow_blank=True)
