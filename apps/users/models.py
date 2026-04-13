from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE=(('admin','admin'),('editor','editor'),('viewer','viewer'))
    role=models.CharField(max_length=20,choices=ROLE,default='viewer')
