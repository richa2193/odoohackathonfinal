from django.db import models
from common.models import BaseModel
from vehicles.models import Vehicle
from drivers.models import Driver

class Trip(BaseModel):
    class Status(models.TextChoices):
        SCHEDULED = 'SCHEDULED', 'Scheduled'
        ON_TRIP = 'ON_TRIP', 'On Trip'
        COMPLETED = 'COMPLETED', 'Completed'
        CANCELLED = 'CANCELLED', 'Cancelled'

    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, related_name='trips')
    driver = models.ForeignKey(Driver, on_delete=models.PROTECT, related_name='trips')
    origin = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    cargo_weight_kg = models.DecimalField(max_digits=10, decimal_places=2)
    start_date = models.DateTimeField(null=True, blank=True)
    end_date = models.DateTimeField(null=True, blank=True)
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.SCHEDULED
    )

    def __str__(self):
        return f"Trip {self.id}: {self.vehicle} driven by {self.driver} ({self.get_status_display()})"
