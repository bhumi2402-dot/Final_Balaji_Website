from django.db import models
from django.utils import timezone


# Create your models here.
class enquiry_table(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    subject = models.CharField(max_length=255,blank=True)
    message = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Appointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    appointment_date = models.DateTimeField()
    department = models.CharField(max_length=100)   # Just text
    doctor = models.CharField(max_length=100)       # Just text
    message = models.TextField(blank=True)

    def __str__(self):
        return f"Appointment with Dr. {self.doctor} in {self.department} on {self.appointment_date}"