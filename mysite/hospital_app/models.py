from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.contrib.auth.models import AbstractUser

USER_ROLE = (
    ('patient', 'patient'),
    ('doctor', 'doctor')
)

class UserProfile(AbstractUser):
    role = models.CharField(max_length=10, choices=USER_ROLE, default='patient')
    phone_number = PhoneNumberField(default='KG', null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_image')

class Doctor(UserProfile):
    specialty = models.CharField(max_length=32)
    department = models.CharField(max_length=32)
    shift_start = models.TimeField()
    shift_end = models.TimeField()
    working_days = models.PositiveSmallIntegerField()
    price = models.PositiveSmallIntegerField()

class PatientProfile(UserProfile):
    emergency_contact = PhoneNumberField()
    BLOOD_TYPE_CHOICES = [
        ('A+', 'A Positive'),
        ('A-', 'A Negative'),
        ('B+', 'B Positive'),
        ('B-', 'B Negative'),
        ('AB+', 'AB Positive'),
        ('AB-', 'AB Negative'),
        ('O+', 'O Positive'),
        ('O-', 'O Negative'),
    ]
    blood_type = models.CharField(max_length=32, choices=BLOOD_TYPE_CHOICES)

class Appointment(models.Model):
    patient = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    doctor = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    date_time = models.DateTimeField
    APPOINTMENT_STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    status = models.CharField(max_length=20, choices=APPOINTMENT_STATUS_CHOICES)

class MedicalRecord(models.Model):
    patient = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    doctor = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    diagnosis = models.CharField(max_length=42)
    treatment = models.CharField(50)
    prescribed_medication = models.CharField(max_length=32)
    created_at = models.DateTimeField()

class Feedback(models.Model):
    patient = models.ForeignKey(UserProfile, on_delete=models.CASCADE())
    doctor = models.ForeignKey(UserProfile, on_delete=models.CASCADE())
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)
    comment = models.TextField(null=True, blank=True)


