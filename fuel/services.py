from .models import FuelLog
from django.db.models import Sum

def calculate_fuel_efficiency(vehicle_id):
    """
    Returns the overall fuel efficiency (Distance / Fuel) for a given vehicle.
    """
    logs = FuelLog.objects.filter(vehicle_id=vehicle_id).aggregate(
        total_distance=Sum('distance_traveled_km'),
        total_fuel=Sum('quantity_liters')
    )
    
    total_dist = logs.get('total_distance') or 0
    total_fuel = logs.get('total_fuel') or 0
    
    if total_fuel > 0:
        return total_dist / total_fuel
    return 0.0
