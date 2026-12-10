from django.db import models

class Doctor(models.Model):
    SPECIALTIES = [
        ('General', 'General Practitioner'),
        ('Pediatrics', 'Pediatrics'),
        ('Cardiology', 'Cardiology'),
        ('Dermatology', 'Dermatology'),
        ('Surgery', 'Surgery'),
        ('Other', 'Other'),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    specialty = models.CharField(max_length=50, choices=SPECIALTIES)
    phone = models.CharField(max_length=15, blank=True)
    email = models.EmailField(blank=True, null=True)
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name} ({self.specialty})"
