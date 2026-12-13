from django.conf import settings
from django.db import models


class Profile(models.Model):
    """Extra info for each user. For now it just stores their role."""

    class Role(models.TextChoices):
        STUDENT = "student", "Student"
        TUTOR = "tutor", "Tutor"
        ADMIN = "admin", "Admin"

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.STUDENT)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class Availability(models.Model):
    """One time slot that a tutor has opened up for booking."""

    tutor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="availabilities",
    )
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    class Meta:
        ordering = ["start_time"]
        verbose_name_plural = "availabilities"

    def __str__(self):
        return f"{self.tutor.username}: {self.start_time:%b %d %I:%M %p} - {self.end_time:%I:%M %p}"

    @property
    def is_open(self):
        """A slot is open if it has no appointment, or only cancelled ones."""
        return not self.appointments.exclude(status=Appointment.Status.CANCELLED).exists()


class Appointment(models.Model):
    """A student booking one availability slot."""

    class Status(models.TextChoices):
        BOOKED = "booked", "Booked"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"
        NO_SHOW = "no_show", "No show"

    class Mode(models.TextChoices):
        IN_PERSON = "in_person", "In person"
        ONLINE = "online", "Online"

    slot = models.ForeignKey(
        Availability, on_delete=models.CASCADE, related_name="appointments"
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.BOOKED
    )
    mode = models.CharField(max_length=10, choices=Mode.choices, default=Mode.IN_PERSON)
    topic = models.CharField(
        max_length=200, blank=True, help_text="What do you want help with?"
    )
    draft_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["slot__start_time"]

    def __str__(self):
        return f"{self.student.username} with {self.slot.tutor.username} ({self.status})"


class SessionReport(models.Model):
    """The tutor's summary after an appointment is done."""

    appointment = models.OneToOneField(
        Appointment, on_delete=models.CASCADE, related_name="report"
    )
    summary = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report for {self.appointment}"
