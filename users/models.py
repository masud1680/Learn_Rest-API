from django.db import models
from django.contrib.auth.models import AbstractUser
from users.managers import CustomeUserManager
# Create your models here.


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(max_length=200, blank=True, null=True)

    USERNAME_FIELD  = 'email' # username field ar altarnative email field assign korlam
    REQUIRED_FIELDS = []

    objects = CustomeUserManager()
    
    def __str__(self):
        return self.email