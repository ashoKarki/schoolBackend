from django.db import models
from apps.core.models import BaseModel

class Event(BaseModel):
    title_en=models.CharField(max_length=255)
    title_np=models.CharField(max_length=255)
    description_en=models.TextField()
    description_np=models.TextField()
    date=models.DateTimeField()
