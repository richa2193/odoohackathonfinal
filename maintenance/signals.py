from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import MaintenanceLog
from vehicles.models import Vehicle

@receiver(post_save, sender=MaintenanceLog)
def update_vehicle_status_on_maintenance(sender, instance, created, **kwargs):
    """
    Update Vehicle status based on maintenance log.
    - Start (OPEN): Vehicle -> IN_SHOP
    - Close (CLOSED): Vehicle -> AVAILABLE (unless RETIRED)
    """
    vehicle = instance.vehicle
    
    if instance.status == MaintenanceLog.Status.OPEN:
        if vehicle.status != Vehicle.Status.IN_SHOP:
            vehicle.status = Vehicle.Status.IN_SHOP
            vehicle.save(update_fields=['status'])
            
    elif instance.status == MaintenanceLog.Status.CLOSED:
        if vehicle.status == Vehicle.Status.IN_SHOP:
            # We don't restore to available if it's retired, but since we only transition from IN_SHOP, 
            # if it's IN_SHOP, it wasn't retired yet (unless directly modified in DB). 
            # Let's be explicit.
            vehicle.status = Vehicle.Status.AVAILABLE
            vehicle.save(update_fields=['status'])
