from django.test import TestCase
from rest_framework.test import APIClient

class AvailabilityTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_availability_ok(self):
        resp = self.client.get('/api/calendly/availability', {
            'date': '2025-11-12',
            'appointment_type': 'consultation'
        })
        self.assertEqual(resp.status_code, 200)
        self.assertIn('available_slots', resp.json())

    def test_booking_and_conflict(self):
        resp = self.client.post('/api/calendly/book', {
            "appointment_type": "consultation",
            "date": "2025-11-12",
            "start_time": "10:00",
            "patient": {
                "name": "John Doe",
                "email": "john@example.com",
                "phone": "+1-555-0100"
            },
            "reason": "Annual checkup"
        }, format='json')
        self.assertEqual(resp.status_code, 201)

        resp2 = self.client.post('/api/calendly/book', {
            "appointment_type": "followup",
            "date": "2025-11-12",
            "start_time": "10:15",
            "patient": {
                "name": "Jane",
                "email": "jane@example.com",
                "phone": "+1-555-0111"
            },
            "reason": "Follow up"
        }, format='json')
        self.assertEqual(resp2.status_code, 409)
