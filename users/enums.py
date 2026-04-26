from django.db import models

class Roles(models.TextChoices):  
    ADMIN = 'ADMIN'
    SUPERVISOR = 'SUPERVISOR'
    ENGINEER = 'ENGINEER'
    TECHNICIAN = 'TECHNICIAN'