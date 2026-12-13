from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Appointment, Availability

User = get_user_model()


class SchedulingTests(TestCase):
    def setUp(self):
        self.tutor = User.objects.create_user("tutor1", password="pass12345")
        self.student = User.objects.create_user("student1", password="pass12345")
        start = timezone.now() + timedelta(days=1)
        self.slot = Availability.objects.create(
            tutor=self.tutor, start_time=start, end_time=start + timedelta(minutes=45)
        )

    def test_home_shows_open_slot(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "tutor1")

    def test_booked_slot_is_not_open(self):
        Appointment.objects.create(slot=self.slot, student=self.student)
        self.assertFalse(self.slot.is_open)

    def test_cancelled_appointment_frees_the_slot(self):
        Appointment.objects.create(
            slot=self.slot,
            student=self.student,
            status=Appointment.Status.CANCELLED,
        )
        self.assertTrue(self.slot.is_open)

    def test_my_appointments_needs_login(self):
        response = self.client.get(reverse("my_appointments"))
        self.assertEqual(response.status_code, 302)
