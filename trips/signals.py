from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Trip
from vehicles.models import Vehicle
from drivers.models import Driver

@receiver(post_save, sender=Trip)
def update_vehicle_driver_status(sender, instance, created, **kwargs):
    """
    Automatically update Vehicle and Driver statuses based on Trip status.
    - Dispatch automatically changes Vehicle and Driver to ON_TRIP.
    - Complete Trip automatically changes Vehicle and Driver to AVAILABLE.
    - Cancelled Trip restores Vehicle and Driver to AVAILABLE.
    """
    vehicle = instance.vehicle
    driver = instance.driver
    
    if instance.status == Trip.Status.ON_TRIP:
        if vehicle.status != Vehicle.Status.ON_TRIP:
            vehicle.status = Vehicle.Status.ON_TRIP
            vehicle.save(update_fields=['status'])
            
        if driver.status != Driver.Status.ON_TRIP:
            driver.status = Driver.Status.ON_TRIP
            driver.save(update_fields=['status'])
            
    elif instance.status in [Trip.Status.COMPLETED, Trip.Status.CANCELLED]:
        if vehicle.status == Vehicle.Status.ON_TRIP:
            vehicle.status = Vehicle.Status.AVAILABLE
            vehicle.save(update_fields=['status'])
            
        if driver.status == Driver.Status.ON_TRIP:
            driver.status = Driver.Status.AVAILABLE
            driver.save(update_fields=['status'])
