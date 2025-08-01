from django.contrib import admin
from .models import Appointment, enquiry_table



class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'message', 'date')  # Show fields in table
    search_fields = ('name', 'email', 'subject')  # Add search bar
    list_filter = ('date',)  # Add filter by date

admin.site.register(enquiry_table, EnquiryAdmin)  # Register with custom admin

class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'appointment_date', 'department', 'doctor', 'message')
    list_filter = ('appointment_date', 'department')  # Optional: filters on right sidebar
    search_fields = ('name', 'email', 'doctor')       # Optional: search bar

admin.site.register(Appointment, AppointmentAdmin)
