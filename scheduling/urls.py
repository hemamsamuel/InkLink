from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("appointments/", views.my_appointments, name="my_appointments"),
    path("slots/<int:slot_id>/book/", views.book_slot, name="book_slot"),
    path(
        "appointments/<int:appointment_id>/cancel/",
        views.cancel_appointment,
        name="cancel_appointment",
    ),
    path(
        "appointments/<int:appointment_id>/report/",
        views.write_report,
        name="write_report",
    ),
]
