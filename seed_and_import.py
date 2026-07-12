"""
Generates all missing vehicles (IDs 1-20) and drivers (IDs 1-20) needed
by the imported JSON files, then re-runs the full import.
"""
import os
import django
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'TransitOps.settings')
django.setup()

from vehicles.models import Vehicle
from drivers.models import Driver

MAKES = ['Tata', 'Volvo', 'Scania', 'Ashok Leyland', 'Eicher', 'Mercedes-Benz', 'MAN', 'BharatBenz', 'FUSO', 'Mahindra']
MODELS_LIST = ['Prima', 'FH16', 'R500', 'Captain', 'Pro', 'Actros', 'TGS', 'CTI', 'Canter', 'Blazo']
FIRST_NAMES = ['Ravi', 'Suresh', 'Mohan', 'Anil', 'Vijay', 'Ramesh', 'Deepak', 'Sanjay', 'Manoj', 'Prakash',
               'Rahul', 'Amit', 'Nitin', 'Sunil', 'Kiran', 'Ganesh', 'Rajesh', 'Ashok', 'Vinod', 'Harish']
LAST_NAMES  = ['Kumar', 'Sharma', 'Patel', 'Singh', 'Yadav', 'Gupta', 'Verma', 'Joshi', 'Mishra', 'Tiwari',
               'Shah', 'Mehta', 'Nair', 'Reddy', 'Iyer', 'Das', 'Roy', 'Rao', 'Bhat', 'Pillai']

print("Creating missing vehicles and drivers...")

# Create vehicles 1-20
for i in range(1, 21):
    if not Vehicle.objects.filter(pk=i).exists():
        v = Vehicle(
            pk=i,
            registration_number=f'GJ-{10+i:02d}-{1000+i}',
            make=MAKES[(i-1) % len(MAKES)],
            model=MODELS_LIST[(i-1) % len(MODELS_LIST)],
            year=2018 + (i % 6),
            capacity_kg=10000 + (i * 500),
            acquisition_cost=1000000 + (i * 50000),
            status=Vehicle.Status.AVAILABLE,
        )
        v.save()
        print(f"  Created Vehicle #{i}: {v.registration_number}")

# Create drivers 1-20
for i in range(1, 21):
    if not Driver.objects.filter(pk=i).exists():
        d = Driver(
            pk=i,
            first_name=FIRST_NAMES[i-1],
            last_name=LAST_NAMES[i-1],
            license_number=f'GJ-DL-{2000+i}',
            license_expiry_date=date.today() + timedelta(days=365 + i * 30),
            status=Driver.Status.AVAILABLE,
        )
        d.save()
        print(f"  Created Driver #{i}: {d.first_name} {d.last_name}")

print("\nAll vehicles and drivers ready. Running full import now...\n")

# Now run the full import
import importlib, import_json_data
importlib.reload(import_json_data)
import_json_data.import_roles()
import_json_data.import_trips()
import_json_data.import_maintenance()
import_json_data.import_fuel_logs()
import_json_data.import_expenses()

print("\nFull import complete!")
