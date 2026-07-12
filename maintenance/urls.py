from django.urls import path
from .views import (
    MaintenanceListView, MaintenanceCreateView, MaintenanceUpdateView, MaintenanceDeleteView
)

urlpatterns = [
    path('', MaintenanceListView.as_view(), name='maintenance-list'),
    path('add/', MaintenanceCreateView.as_view(), name='maintenance-create'),
    path('<int:pk>/edit/', MaintenanceUpdateView.as_view(), name='maintenance-edit'),
    path('<int:pk>/delete/', MaintenanceDeleteView.as_view(), name='maintenance-delete'),
]
