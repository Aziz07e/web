from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.
class status(models.TextChoices):
    PENDING='PANDING','EN attente',
    CONFIRMED='Confirmed','confirme',
    CANCELLED='CANCELLED','annule',
class Appointement(models.Model):
    reason=models.TextField()
    reason=models.FileField(blank=True,
                            upload_to='prescriptions/',
                            validators=[FileExtensionValidator(allowed_extensions=['pdf'])])
    status=models.CharField(choices=status.choices,default=Status.PENDING)
    duration_minutes=models.PositiveIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    patient=models.ForeignKey('AccountApp.patirnt',on_delete=models.CASCADE,related_name='appointement')
    doctor=models.ForeignKey('AccountApp.Doctor',on_delete=models.CASCADE,related_name='appointement')
    class Meta:
        verbose_name="Rendez-vous",
        verbose_name_plural="Rendez-vous"
        