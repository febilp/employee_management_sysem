from django.core.validators import MinValueValidator
from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.name
