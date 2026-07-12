from django.urls import path
from .views import (
    VehicleListView, VehicleCreateView, VehicleUpdateView, VehicleDeleteView
)

urlpatterns = [
    path('', VehicleListView.as_view(), name='vehicle-list'),
    path('add/', VehicleCreateView.as_view(), name='vehicle-create'),
    path('<int:pk>/edit/', VehicleUpdateView.as_view(), name='vehicle-edit'),
    path('<int:pk>/delete/', VehicleDeleteView.as_view(), name='vehicle-delete'),
]
