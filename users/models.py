# users/models.py
from django.db import models
from uuid import uuid4
from users.enums import Roles

class User(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, unique=True, default=uuid4)
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(null=True, blank=True)
    password = models.CharField(max_length=255, blank=True)
    fullname = models.CharField(max_length=300)
    phone = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)
    is_delete = models.BooleanField(default=False)
    role = models.CharField(
        max_length=20,
        choices=Roles.choices,
        default=Roles.TECHNICIAN
    )
    photo = models.CharField(max_length=500, null=True, blank=True)
    is_connected = models.BooleanField(default=False)
    last_login_at = models.DateTimeField(null=True, blank=True)


    # Before insert, before update
    def save(self, *args, **kwargs):
        self.username = self.username.lower().strip()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.username

    class Meta:
        db_table = 'users'