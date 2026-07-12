from django.urls import path
from .views import FuelListView, FuelCreateView, FuelUpdateView, FuelDeleteView

urlpatterns = [
    path('', FuelListView.as_view(), name='fuel-list'),
    path('add/', FuelCreateView.as_view(), name='fuel-create'),
    path('<int:pk>/edit/', FuelUpdateView.as_view(), name='fuel-edit'),
    path('<int:pk>/delete/', FuelDeleteView.as_view(), name='fuel-delete'),
]
