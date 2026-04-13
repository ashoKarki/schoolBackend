from django.db import models
from apps.core.models import BaseModel

class Blog(BaseModel):
    title_en=models.CharField(max_length=255)
    title_np=models.CharField(max_length=255)
    content_en=models.TextField()
    content_np=models.TextField()
    published=models.BooleanField(default=False)
