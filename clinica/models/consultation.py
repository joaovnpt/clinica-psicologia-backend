from django.db import models
from .patient import Patient

class Consultation(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name='consultations')
    date = models.DateField()
    time = models.TimeField()
    duration = models.TimeField()
    notes = models.TextField(blank=True, null=True)