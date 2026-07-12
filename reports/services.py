from vehicles.models import Vehicle
from expenses.services import get_operational_cost
from django.db.models import Sum

def calculate_vehicle_roi(vehicle_id):
    """
    ROI = (Revenue - Operational Cost) / Acquisition Cost
    For simplicity, assume Revenue is tracked somewhere, or we just pass it in.
    We'll assume Revenue is 0 for now as it wasn't strictly defined in models,
    or we can assume trips generate revenue. Since no revenue field exists,
    ROI will be negative based on expenses.
    """
    vehicle = Vehicle.objects.get(id=vehicle_id)
    operational_cost = get_operational_cost(vehicle_id)
    
    # Placeholder for Revenue (e.g. from trips if we had a revenue field)
    revenue = 0.0 
    
    if vehicle.acquisition_cost and vehicle.acquisition_cost > 0:
        roi = (revenue - operational_cost) / float(vehicle.acquisition_cost)
        return roi * 100 # percentage
    return 0.0

def get_fleet_utilization():
    """
    Percentage of vehicles currently on trip out of total active fleet (not retired).
    """
    active_vehicles = Vehicle.objects.exclude(status=Vehicle.Status.RETIRED)
    total_active = active_vehicles.count()
    if total_active == 0:
        return 0.0
    
    on_trip = active_vehicles.filter(status=Vehicle.Status.ON_TRIP).count()
    return (on_trip / total_active) * 100
