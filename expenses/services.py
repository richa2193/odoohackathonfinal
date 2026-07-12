from django.db.models import Sum
from .models import Expense
from fuel.models import FuelLog
from maintenance.models import MaintenanceLog

def get_operational_cost(vehicle_id=None):
    """
    Returns the total operational cost (Fuel + Maintenance + Other Expenses).
    If vehicle_id is provided, calculates for that specific vehicle.
    """
    total_cost = 0.0
    
    expenses_query = Expense.objects.all()
    fuel_query = FuelLog.objects.all()
    maintenance_query = MaintenanceLog.objects.all()
    
    if vehicle_id:
        expenses_query = expenses_query.filter(vehicle_id=vehicle_id)
        fuel_query = fuel_query.filter(vehicle_id=vehicle_id)
        maintenance_query = maintenance_query.filter(vehicle_id=vehicle_id)
        
    expenses_total = expenses_query.aggregate(total=Sum('amount'))['total'] or 0
    fuel_total = fuel_query.aggregate(total=Sum('cost'))['total'] or 0
    maintenance_total = maintenance_query.aggregate(total=Sum('cost'))['total'] or 0
    
    total_cost = float(expenses_total) + float(fuel_total) + float(maintenance_total)
    return total_cost
