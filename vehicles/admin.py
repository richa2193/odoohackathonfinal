from django.contrib import admin
from .models import Vehicle

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('registration_number', 'make', 'model', 'year', 'status', 'capacity_kg')
    list_filter = ('status', 'make', 'year')
    search_fields = ('registration_number', 'make', 'model')
    ordering = ('-created_at',)
    
    # Read-only fields where required, though mostly editable in standard CRUD. 
    # For now, just timestamps.
    readonly_fields = ('created_at', 'updated_at')
