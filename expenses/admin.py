from django.contrib import admin
from .models import Expense

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('id', 'date', 'category', 'amount', 'vehicle', 'trip')
    list_filter = ('category', 'date')
    search_fields = ('description', 'vehicle__registration_number')
    readonly_fields = ('created_at', 'updated_at')
