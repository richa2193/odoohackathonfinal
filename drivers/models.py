from django.db import models
from common.models import BaseModel
from django.utils import timezone

class Driver(BaseModel):
    class Status(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Available'
        ON_TRIP = 'ON_TRIP', 'On Trip'
        SUSPENDED = 'SUSPENDED', 'Suspended'

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    license_number = models.CharField(max_length=50, unique=True)
    license_expiry_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.license_number} ({self.get_status_display()})"
    
    @property
    def is_license_expired(self):
        return self.license_expiry_date < timezone.now().date()
