from django.db import models
from django.utils.text import slugify

# Create your models here.
class Patient(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True,blank=True)
    dob = models.DateField( auto_now=False, auto_now_add=False)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

     
    def save(self,*args, **kwargs):
        if not self.slug:
            base_slug=slugify(self.name) 
            slug = base_slug
            counter=1
            while Doctor.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug 
        super().save(*args, **kwargs)    


    def __str__(self):
        return self.name
    


class Doctor(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True, blank=True)
    speciality = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)



    def save(self,*args, **kwargs):
        if not self.slug:
            base_slug=slugify(self.name)
            slug = base_slug
            counter=1
            while Doctor.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug    
        super().save(*args, **kwargs)


    def __str__(self):
        return self.name    




class Appointment(models.Model):
    STATUS_CHOICES=[
        ("Scheduled","Scheduled"),
        ("Completed","Completed"),
        ("Cancelled","Cancelled"),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date   = models.DateTimeField(auto_now_add=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Scheduled")
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return f"{self.patient.name} with {self.doctor.name} on {self.date}"