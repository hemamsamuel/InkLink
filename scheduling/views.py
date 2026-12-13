from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render
from django.utils import timezone

from .models import Appointment, Availability


def home(request):
    """Show upcoming open slots."""
    upcoming = Availability.objects.filter(start_time__gte=timezone.now())
    open_slots = [slot for slot in upcoming if slot.is_open]
    return render(request, "scheduling/home.html", {"open_slots": open_slots})


@login_required
def my_appointments(request):
    """Show the logged-in student's appointments."""
    appointments = Appointment.objects.filter(student=request.user)
    return render(
        request, "scheduling/my_appointments.html", {"appointments": appointments}
    )


# ---- Stubs below: these are the next things to build ----


@login_required
def book_slot(request, slot_id):
    # TODO: show a form (topic, mode, draft notes), check the slot is still open,
    # then create the Appointment.
    return HttpResponse("TODO: book slot")


@login_required
def cancel_appointment(request, appointment_id):
    # TODO: only the student who booked it can cancel; set status to cancelled.
    return HttpResponse("TODO: cancel appointment")


@login_required
def write_report(request, appointment_id):
    # TODO: only the tutor on the appointment can write the report.
    return HttpResponse("TODO: write session report")
