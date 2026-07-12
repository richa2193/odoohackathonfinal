from django.db import models
from common.models import BaseModel
from vehicles.models import Vehicle
from trips.models import Trip

class Expense(BaseModel):
    class Category(models.TextChoices):
        MAINTENANCE = 'MAINTENANCE', 'Maintenance'
        FUEL = 'FUEL', 'Fuel'
        TOLLS = 'TOLLS', 'Tolls'
        INSURANCE = 'INSURANCE', 'Insurance'
        OTHER = 'OTHER', 'Other'

    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='expenses', null=True, blank=True)
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='expenses', null=True, blank=True)
    
    date = models.DateField()
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.OTHER
    )
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.get_category_display()} - ${self.amount} on {self.date}"
