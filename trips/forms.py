from django import forms
from .models import Trip
from vehicles.models import Vehicle
from drivers.models import Driver
from django.core.exceptions import ValidationError

class TripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()
        vehicle = cleaned_data.get('vehicle')
        driver = cleaned_data.get('driver')
        cargo_weight = cleaned_data.get('cargo_weight_kg')
        status = cleaned_data.get('status')
        
        # If creating a new trip or updating a scheduled one to ON_TRIP, do the checks
        # Assuming in Django admin, these rules are validated when the form is submitted
        
        if vehicle and driver and cargo_weight is not None:
            if cargo_weight > vehicle.capacity_kg:
                raise ValidationError({"cargo_weight_kg": "Cargo weight cannot exceed vehicle capacity."})
                
            if status in [Trip.Status.SCHEDULED, Trip.Status.ON_TRIP]:
                # If creating or dispatching, check vehicle and driver availability.
                # However, if this trip is ALREADY ON_TRIP, we shouldn't fail if the vehicle is ON_TRIP for THIS trip.
                # So we check if the vehicle is ON_TRIP and NOT assigned to this trip.
                
                # If it's a new instance or vehicle changed
                if self.instance.pk is None or self.instance.vehicle != vehicle:
                    if vehicle.status == Vehicle.Status.RETIRED:
                        raise ValidationError({"vehicle": "Retired vehicles cannot be assigned."})
                    if vehicle.status == Vehicle.Status.IN_SHOP:
                        raise ValidationError({"vehicle": "Vehicles in shop cannot be assigned."})
                    if vehicle.status == Vehicle.Status.ON_TRIP:
                        raise ValidationError({"vehicle": "Vehicle already On Trip cannot be assigned."})
                
                # Check Driver
                if self.instance.pk is None or self.instance.driver != driver:
                    if driver.is_license_expired:
                        raise ValidationError({"driver": "Expired license drivers cannot be assigned."})
                    if driver.status == Driver.Status.SUSPENDED:
                        raise ValidationError({"driver": "Suspended drivers cannot be assigned."})
                    if driver.status == Driver.Status.ON_TRIP:
                        raise ValidationError({"driver": "Driver already On Trip cannot be assigned."})

        return cleaned_data
