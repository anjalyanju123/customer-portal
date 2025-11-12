from django.db import models

# Create your models here.
class Customer(models.Model):
    Name = models.CharField(max_length=50)
    Email = models.EmailField(unique=True)
    Address = models.TextField()
    Country = models.CharField(max_length=50)
    Contact_number1 = models.IntegerField()
    Contact_number2 = models.IntegerField()