from django.db import models
from apps.core.models import BaseModel

class Page(BaseModel):
    slug=models.SlugField(unique=True)
    title_en=models.CharField(max_length=255)
    title_np=models.CharField(max_length=255)
    content_en=models.TextField()
    content_np=models.TextField()
