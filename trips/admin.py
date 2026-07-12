from django.contrib import admin
from .models import Trip
from .forms import TripForm

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    form = TripForm
    list_display = ('id', 'vehicle', 'driver', 'origin', 'destination', 'cargo_weight_kg', 'status')
    list_filter = ('status', 'vehicle', 'driver')
    search_fields = ('origin', 'destination', 'vehicle__registration_number', 'driver__license_number')
    readonly_fields = ('created_at', 'updated_at')
