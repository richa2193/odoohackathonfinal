from django.contrib import admin
from .models import FuelLog

@admin.register(FuelLog)
class FuelLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'vehicle', 'date', 'quantity_liters', 'cost', 'distance_traveled_km')
    list_filter = ('date',)
    search_fields = ('vehicle__registration_number',)
    readonly_fields = ('created_at', 'updated_at')
