from django.urls import path
from .views import (
    TripListView, TripCreateView, TripUpdateView, TripDeleteView
)

urlpatterns = [
    path('', TripListView.as_view(), name='trip-list'),
    path('add/', TripCreateView.as_view(), name='trip-create'),
    path('<int:pk>/edit/', TripUpdateView.as_view(), name='trip-edit'),
    path('<int:pk>/delete/', TripDeleteView.as_view(), name='trip-delete'),
]
