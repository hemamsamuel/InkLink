from django.contrib import admin

from .models import Appointment, Availability, Profile, SessionReport


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role")
    list_filter = ("role",)


@admin.register(Availability)
class AvailabilityAdmin(admin.ModelAdmin):
    list_display = ("tutor", "start_time", "end_time")
    list_filter = ("tutor",)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("student", "slot", "status", "mode")
    list_filter = ("status", "mode")


@admin.register(SessionReport)
class SessionReportAdmin(admin.ModelAdmin):
    list_display = ("appointment", "created_at")
