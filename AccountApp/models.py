from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.
phone_validator=RegexValidator(
    regex=r'^/d{8}$',
    message="le numero de telephone doit etre de 8 chiffres"

)
national_id_validator=RegexValidator(
    regex=r'^/d{8}$',
    message="le cin invalide"
)
def validate_past_date(value):
    if value>=timezon.localdate() :
        raise validationError("la date doit etre anterieure a l'interieur a la date de jour")



class User(AbstractUser):
    pass



class Patient (User):
    license_number=models.CharField(max_length=6,unique=True,validators=[RegexValidator])
    class Meta:
        verbose_name="patient",
        verbose_name_plural="patients"
    def __str__(self):
        return f"Mr/Mrs {self.first_name} {self.last_name}"

class Speciality(models.Model):
    #name=models.CharField('Specialite',max_length=100,unique=True)
    name=models.CharField()
    class Meta:
        verbose_name="Specialite",
        verbose_name_plural="specialites"

    def __str__(self):
        return self.name
        


class Docteur(User):
    license_nummber=models.CharField("Numero d'inscription d'ordre",max_length=6,unique=True,validators=[MinLengthValidator
                                                            (6,message="Le numero d'inscription" "doit contenir exactement 6 caracteres")])
    specialities=models.ManyToManyField(Speciality,related_name='doctors')
    class Meta:
        verbose_name="medecin",
        verbose_name_plural="medecins"
        ordering: ['license_number']
    def __str__(self):
        return f"Dr {self.first_name} {self.last_name}"

#Methode 1
birth_date=models.DateField(validators=[validate_past_date])
#Methode 2
birth_date=models.CharField()
def clean(self):
    super.clean()
    if self.birth_date and self.birth_date >= timezone.localdate():
        raise ValidationError("la date doit entre anterieure a la date de birth")