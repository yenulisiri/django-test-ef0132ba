from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    """
    Represents a single calculation performed by the calculator.
    Stores the operands, operation type, and the result.
    """
    first_number = models.FloatField()
    second_number = models.FloatField()
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division'),
    ])
    result = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_number} {self.operation} {self.second_number} = {self.result}"