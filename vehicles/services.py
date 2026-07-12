from .models import Vehicle

def get_available_vehicles():
    return Vehicle.objects.filter(status=Vehicle.Status.AVAILABLE)

def get_vehicles_by_status(status):
    return Vehicle.objects.filter(status=status)

def update_vehicle_status(vehicle, new_status):
    vehicle.status = new_status
    vehicle.save(update_fields=['status'])
    return vehicle
