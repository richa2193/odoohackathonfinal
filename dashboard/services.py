from vehicles.models import Vehicle
from drivers.models import Driver
from trips.models import Trip
from maintenance.models import MaintenanceLog
from expenses.models import Expense
from fuel.models import FuelLog
from reports.services import get_fleet_utilization
from expenses.services import get_operational_cost
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
import json

def get_dashboard_kpis():
    """
    Aggregates KPI data and chart data for the dashboard.
    """
    total_vehicles = Vehicle.objects.exclude(status=Vehicle.Status.RETIRED).count()
    vehicles_available = Vehicle.objects.filter(status=Vehicle.Status.AVAILABLE).count()
    vehicles_on_trip = Vehicle.objects.filter(status=Vehicle.Status.ON_TRIP).count()
    vehicles_in_shop = Vehicle.objects.filter(status=Vehicle.Status.IN_SHOP).count()
    vehicles_retired = Vehicle.objects.filter(status=Vehicle.Status.RETIRED).count()

    active_trips = Trip.objects.filter(status=Trip.Status.ON_TRIP).count()
    available_drivers = Driver.objects.filter(status=Driver.Status.AVAILABLE).count()

    fleet_utilization = get_fleet_utilization()
    total_operational_cost = get_operational_cost()
    open_maintenance = MaintenanceLog.objects.filter(status=MaintenanceLog.Status.OPEN).count()

    # ── Chart 1: Vehicle Status Doughnut ──────────────────────────────────
    vehicle_status_chart = json.dumps({
        'labels': ['Available', 'On Trip', 'In Shop', 'Retired'],
        'data': [vehicles_available, vehicles_on_trip, vehicles_in_shop, vehicles_retired],
        'colors': ['#198754', '#0d6efd', '#ffc107', '#dc3545'],
    })

    # ── Chart 2: Trip Status Bar Chart ────────────────────────────────────
    trip_counts = {s: 0 for s in Trip.Status.values}
    for row in Trip.objects.values('status').annotate(cnt=Count('id')):
        trip_counts[row['status']] = row['cnt']

    trip_status_chart = json.dumps({
        'labels': ['Scheduled', 'On Trip', 'Completed', 'Cancelled'],
        'data': [
            trip_counts.get(Trip.Status.SCHEDULED, 0),
            trip_counts.get(Trip.Status.ON_TRIP, 0),
            trip_counts.get(Trip.Status.COMPLETED, 0),
            trip_counts.get(Trip.Status.CANCELLED, 0),
        ],
        'colors': ['#6f42c1', '#0d6efd', '#198754', '#dc3545'],
    })

    # ── Chart 3: Expense by Category Bar Chart ────────────────────────────
    expense_data = (
        Expense.objects
        .values('category')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )
    expense_cat_chart = json.dumps({
        'labels': [row['category'].replace('_', ' ').title() for row in expense_data],
        'data': [float(row['total']) for row in expense_data],
        'colors': ['#0dcaf0', '#fd7e14', '#20c997', '#d63384', '#6f42c1', '#0d6efd'],
    })

    # ── Chart 4: Fuel Cost vs Maintenance Cost per Month (Line Chart) ─────
    fuel_monthly = (
        FuelLog.objects
        .annotate(month=TruncMonth('date'))
        .values('month')
        .annotate(total=Sum('cost'))
        .order_by('month')
    )
    maint_monthly = (
        MaintenanceLog.objects
        .annotate(month=TruncMonth('start_date'))
        .values('month')
        .annotate(total=Sum('cost'))
        .order_by('month')
    )

    def _months_map(qs):
        return {row['month'].strftime('%b %Y'): float(row['total']) for row in qs if row['month']}

    fuel_map  = _months_map(fuel_monthly)
    maint_map = _months_map(maint_monthly)
    all_months = sorted(set(list(fuel_map.keys()) + list(maint_map.keys())))

    monthly_cost_chart = json.dumps({
        'labels': all_months,
        'fuel':  [fuel_map.get(m, 0) for m in all_months],
        'maintenance': [maint_map.get(m, 0) for m in all_months],
    })

    return {
        'total_vehicles': total_vehicles,
        'vehicles_available': vehicles_available,
        'vehicles_on_trip': vehicles_on_trip,
        'vehicles_in_shop': vehicles_in_shop,
        'active_trips': active_trips,
        'available_drivers': available_drivers,
        'fleet_utilization_percent': round(fleet_utilization, 2),
        'total_operational_cost': round(total_operational_cost, 2),
        'open_maintenance_tasks': open_maintenance,
        # Charts
        'vehicle_status_chart': vehicle_status_chart,
        'trip_status_chart': trip_status_chart,
        'expense_cat_chart': expense_cat_chart,
        'monthly_cost_chart': monthly_cost_chart,
    }
