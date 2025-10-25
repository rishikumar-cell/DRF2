from django.db import models

# Create your models here.
class api(models.Model):
    api_name = models.CharField(max_length=100)
    content = models.TextField(max_length=200)

