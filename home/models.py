from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    salary = models.IntegerField()

def __str__(self):
    return self.title

# Create your models here.
