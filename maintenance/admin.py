from django.contrib import admin
from .models import MaintenanceLog

@admin.register(MaintenanceLog)
class MaintenanceLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'vehicle', 'status', 'start_date', 'end_date', 'cost')
    list_filter = ('status', 'start_date')
    search_fields = ('vehicle__registration_number', 'description')
    readonly_fields = ('created_at', 'updated_at')
