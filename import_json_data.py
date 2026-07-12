"""
Smart import script to load all JSON files from Downloads into the TransitOps database.
Maps external JSON field names to Django model field names automatically.
"""
import os
import json
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'TransitOps.settings')
django.setup()

from django.contrib.auth.models import Group
from vehicles.models import Vehicle
from drivers.models import Driver
from trips.models import Trip
from maintenance.models import MaintenanceLog
from fuel.models import FuelLog
from expenses.models import Expense

DOWNLOADS = r"C:\Users\admin\Downloads"

def load_json(filename):
    path = os.path.join(DOWNLOADS, filename)
    with open(path, 'r') as f:
        return json.load(f)

# ─── Map expense_type → Expense.Category ─────────────────────────────────────
EXPENSE_CATEGORY_MAP = {
    'Toll':       Expense.Category.TOLLS,
    'Repair':     Expense.Category.MAINTENANCE,
    'Insurance':  Expense.Category.INSURANCE,
    'Fuel':       Expense.Category.FUEL,
    'Parking':    Expense.Category.OTHER,
}

# ─── Map trip status ──────────────────────────────────────────────────────────
TRIP_STATUS_MAP = {
    'Dispatched': Trip.Status.ON_TRIP,
    'Planned':    Trip.Status.SCHEDULED,
    'Completed':  Trip.Status.COMPLETED,
    'Cancelled':  Trip.Status.CANCELLED,
}

# ─── Map maintenance status ────────────────────────────────────────────────────
MAINT_STATUS_MAP = {
    'Completed':   MaintenanceLog.Status.CLOSED,
    'In Progress': MaintenanceLog.Status.OPEN,
    'Pending':     MaintenanceLog.Status.OPEN,
}


def import_roles():
    data = load_json('roles_updated.json')
    created = 0
    for row in data:
        _, was_created = Group.objects.get_or_create(name=row['name'])
        if was_created:
            created += 1
    print(f"[Roles] Imported {created} new groups (skipped duplicates).")


def import_trips():
    data = load_json('trips_updated.json')
    created = 0
    skipped = 0
    for row in data:
        vehicle = Vehicle.objects.filter(pk=row['vehicle_id']).first()
        driver  = Driver.objects.filter(pk=row['driver_id']).first()
        if not vehicle or not driver:
            print(f"  [SKIP] Trip {row['id']}: vehicle_id={row['vehicle_id']} or driver_id={row['driver_id']} not found.")
            skipped += 1
            continue
        status = TRIP_STATUS_MAP.get(row.get('status', ''), Trip.Status.SCHEDULED)
        _, was_created = Trip.objects.get_or_create(
            pk=row['id'],
            defaults=dict(
                vehicle=vehicle,
                driver=driver,
                origin=row.get('source', ''),
                destination=row.get('destination', ''),
                cargo_weight_kg=row.get('cargo_weight', 0),
                status=status,
            )
        )
        if was_created:
            created += 1
    print(f"[Trips] Imported {created} trips, skipped {skipped}.")


def import_maintenance():
    data = load_json('maintenance_logs_updated.json')
    created = 0
    skipped = 0
    for row in data:
        vehicle = Vehicle.objects.filter(pk=row['vehicle_id']).first()
        if not vehicle:
            print(f"  [SKIP] Maintenance {row['id']}: vehicle_id={row['vehicle_id']} not found.")
            skipped += 1
            continue
        status = MAINT_STATUS_MAP.get(row.get('status', ''), MaintenanceLog.Status.OPEN)
        _, was_created = MaintenanceLog.objects.get_or_create(
            pk=row['id'],
            defaults=dict(
                vehicle=vehicle,
                description=row.get('maintenance_type', ''),
                cost=row.get('cost', 0),
                start_date=row.get('start_date'),
                end_date=row.get('end_date'),
                status=status,
            )
        )
        if was_created:
            created += 1
    print(f"[Maintenance] Imported {created} logs, skipped {skipped}.")


def import_fuel_logs():
    data = load_json('fuel_logs_updated.json')
    created = 0
    skipped = 0
    for row in data:
        vehicle = Vehicle.objects.filter(pk=row['vehicle_id']).first()
        if not vehicle:
            print(f"  [SKIP] FuelLog {row['id']}: vehicle_id={row['vehicle_id']} not found.")
            skipped += 1
            continue
        _, was_created = FuelLog.objects.get_or_create(
            pk=row['id'],
            defaults=dict(
                vehicle=vehicle,
                date=row.get('date'),
                quantity_liters=row.get('liters', 0),
                cost=row.get('cost', 0),
                distance_traveled_km=0,  # Not in source JSON, defaulting to 0
            )
        )
        if was_created:
            created += 1
    print(f"[Fuel Logs] Imported {created} logs, skipped {skipped}.")


def import_expenses():
    data = load_json('expenses_updated.json')
    created = 0
    skipped = 0
    for row in data:
        vehicle = Vehicle.objects.filter(pk=row['vehicle_id']).first()
        if not vehicle:
            print(f"  [SKIP] Expense {row['id']}: vehicle_id={row['vehicle_id']} not found.")
            skipped += 1
            continue
        category = EXPENSE_CATEGORY_MAP.get(row.get('expense_type', ''), Expense.Category.OTHER)
        _, was_created = Expense.objects.get_or_create(
            pk=row['id'],
            defaults=dict(
                vehicle=vehicle,
                date=row.get('date'),
                category=category,
                amount=row.get('amount', 0),
                description=row.get('remarks', ''),
            )
        )
        if was_created:
            created += 1
    print(f"[Expenses] Imported {created} expenses, skipped {skipped}.")


if __name__ == '__main__':
    print("=" * 50)
    print("  TransitOps JSON Data Importer")
    print("=" * 50)
    import_roles()
    import_trips()
    import_maintenance()
    import_fuel_logs()
    import_expenses()
    print("=" * 50)
    print("  All done!")
    print("=" * 50)
