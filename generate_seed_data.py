import os
import django
import random
from datetime import timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'TransitOps.settings')
django.setup()

from django.contrib.auth.models import Group
from accounts.models import User
from vehicles.models import Vehicle
from drivers.models import Driver
from trips.models import Trip
from maintenance.models import MaintenanceLog
from fuel.models import FuelLog
from expenses.models import Expense

def seed():
    print("Seeding database...")
    
    # Create Users
    manager, _ = User.objects.get_or_create(username='manager1', defaults={'email': 'manager@test.com', 'role': User.Role.MANAGER})
    manager.set_password('password123')
    manager.save()
    
    dispatcher, _ = User.objects.get_or_create(username='dispatch1', defaults={'email': 'dispatch@test.com', 'role': User.Role.DISPATCHER})
    dispatcher.set_password('password123')
    dispatcher.save()

    # Create Vehicles
    v1, _ = Vehicle.objects.get_or_create(registration_number='ABC-1234', defaults={'make': 'Volvo', 'model': 'FH16', 'year': 2020, 'capacity_kg': 20000, 'acquisition_cost': 150000, 'status': Vehicle.Status.AVAILABLE})
    v2, _ = Vehicle.objects.get_or_create(registration_number='XYZ-9876', defaults={'make': 'Scania', 'model': 'R500', 'year': 2019, 'capacity_kg': 18000, 'acquisition_cost': 120000, 'status': Vehicle.Status.AVAILABLE})
    v3, _ = Vehicle.objects.get_or_create(registration_number='DEF-5678', defaults={'make': 'Mercedes-Benz', 'model': 'Actros', 'year': 2022, 'capacity_kg': 22000, 'acquisition_cost': 180000, 'status': Vehicle.Status.AVAILABLE})

    # Create Drivers
    d1, _ = Driver.objects.get_or_create(license_number='DL-001', defaults={'first_name': 'John', 'last_name': 'Doe', 'license_expiry_date': timezone.now().date() + timedelta(days=365), 'status': Driver.Status.AVAILABLE})
    d2, _ = Driver.objects.get_or_create(license_number='DL-002', defaults={'first_name': 'Jane', 'last_name': 'Smith', 'license_expiry_date': timezone.now().date() + timedelta(days=500), 'status': Driver.Status.AVAILABLE})

    # Create Trips
    t1, _ = Trip.objects.get_or_create(vehicle=v1, driver=d1, origin='New York', destination='Boston', defaults={'cargo_weight_kg': 15000, 'status': Trip.Status.ON_TRIP, 'start_date': timezone.now()})
    
    # Note: signals will automatically update v1 and d1 to ON_TRIP

    # Create Maintenance
    m1, _ = MaintenanceLog.objects.get_or_create(vehicle=v2, start_date=timezone.now().date(), defaults={'description': 'Routine Oil Change', 'cost': 500, 'status': MaintenanceLog.Status.OPEN})
    
    # Note: signals will automatically update v2 to IN_SHOP

    # Create Fuel Logs
    f1, _ = FuelLog.objects.get_or_create(vehicle=v3, date=timezone.now().date(), defaults={'quantity_liters': 150, 'cost': 300, 'distance_traveled_km': 600})
    f2, _ = FuelLog.objects.get_or_create(vehicle=v3, date=timezone.now().date() - timedelta(days=2), defaults={'quantity_liters': 140, 'cost': 280, 'distance_traveled_km': 550})

    # Create Expenses
    e1, _ = Expense.objects.get_or_create(vehicle=v3, date=timezone.now().date(), defaults={'category': Expense.Category.TOLLS, 'amount': 45.50, 'description': 'Highway toll'})
    
    print("Seeding complete.")

if __name__ == '__main__':
    seed()
