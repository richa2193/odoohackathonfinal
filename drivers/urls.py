from django.urls import path
from .views import (
    DriverListView, DriverCreateView, DriverUpdateView, DriverDeleteView
)

urlpatterns = [
    path('', DriverListView.as_view(), name='driver-list'),
    path('add/', DriverCreateView.as_view(), name='driver-create'),
    path('<int:pk>/edit/', DriverUpdateView.as_view(), name='driver-edit'),
    path('<int:pk>/delete/', DriverDeleteView.as_view(), name='driver-delete'),
]
