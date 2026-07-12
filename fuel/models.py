from django.db import models
from common.models import BaseModel
from vehicles.models import Vehicle

class FuelLog(BaseModel):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='fuel_logs')
    date = models.DateField()
    quantity_liters = models.DecimalField(max_digits=10, decimal_places=2)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    distance_traveled_km = models.DecimalField(max_digits=10, decimal_places=2, help_text="Distance traveled since last refuel")

    def __str__(self):
        return f"Fuel for {self.vehicle} on {self.date}"
