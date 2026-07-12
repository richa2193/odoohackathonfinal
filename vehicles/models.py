from django.db import models
from common.models import BaseModel
from django.core.exceptions import ValidationError

class Vehicle(BaseModel):
    class Status(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Available'
        ON_TRIP = 'ON_TRIP', 'On Trip'
        IN_SHOP = 'IN_SHOP', 'In Shop'
        RETIRED = 'RETIRED', 'Retired'

    registration_number = models.CharField(max_length=50, unique=True)
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    capacity_kg = models.DecimalField(max_digits=10, decimal_places=2, help_text="Maximum cargo capacity in kg")
    acquisition_cost = models.DecimalField(max_digits=12, decimal_places=2)
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE
    )

    def __str__(self):
        return f"{self.registration_number} - {self.make} {self.model} ({self.get_status_display()})"
    
    def clean(self):
        # Additional validation can be placed here
        # E.g., once retired, status shouldn't change back easily, though not strictly forbidden.
        pass
