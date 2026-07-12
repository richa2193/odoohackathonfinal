from django.contrib import admin
from .models import Driver

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'license_number', 'license_expiry_date', 'status', 'is_license_expired')
    list_filter = ('status',)
    search_fields = ('first_name', 'last_name', 'license_number')
    readonly_fields = ('created_at', 'updated_at')

    def is_license_expired(self, obj):
        return obj.is_license_expired
    is_license_expired.boolean = True
    is_license_expired.short_description = 'License Expired?'
