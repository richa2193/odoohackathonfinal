"""
URL configuration for TransitOps project.
"""
from django.contrib import admin
from django.urls import path, include
from dashboard.views import DashboardAPIView, DashboardPanelView
from reports.views import FleetReportCSVView
from accounts.views import LoginView, VerifyOTPView, LogoutView, RegisterView

from vehicles.views import VehicleAPIView
from drivers.views import DriverAPIView
from trips.views import TripAPIView
from maintenance.views import MaintenanceAPIView
from fuel.views import FuelAPIView
from expenses.views import ExpenseAPIView

urlpatterns = [

    # ─── Auth Routes ──────────────────────────────────────────────────────
    path('login/', LoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # ─── HTML Backend Panel ───────────────────────────────────────────────
    path('', DashboardPanelView.as_view(), name='panel-dashboard'),

    path('vehicles/', include('vehicles.urls')),
    path('drivers/', include('drivers.urls')),
    path('trips/', include('trips.urls')),
    path('maintenance/', include('maintenance.urls')),
    path('fuel/', include('fuel.urls')),
    path('expenses/', include('expenses.urls')),

    # ─── Django Admin ─────────────────────────────────────────────────────
    path('admin/', admin.site.urls),

    # ─── JSON REST API ────────────────────────────────────────────────────
    path('api/dashboard/', DashboardAPIView.as_view(), name='api-dashboard'),
    path('api/reports/fleet-csv/', FleetReportCSVView.as_view(), name='fleet-report-csv'),

    path('api/vehicles/', VehicleAPIView.as_view(), name='api-vehicles-list'),
    path('api/vehicles/<int:pk>/', VehicleAPIView.as_view(), name='api-vehicles-detail'),

    path('api/drivers/', DriverAPIView.as_view(), name='api-drivers-list'),
    path('api/drivers/<int:pk>/', DriverAPIView.as_view(), name='api-drivers-detail'),

    path('api/trips/', TripAPIView.as_view(), name='api-trips-list'),
    path('api/trips/<int:pk>/', TripAPIView.as_view(), name='api-trips-detail'),

    path('api/maintenance/', MaintenanceAPIView.as_view(), name='api-maintenance-list'),
    path('api/maintenance/<int:pk>/', MaintenanceAPIView.as_view(), name='api-maintenance-detail'),

    path('api/fuel/', FuelAPIView.as_view(), name='api-fuel-list'),
    path('api/fuel/<int:pk>/', FuelAPIView.as_view(), name='api-fuel-detail'),

    path('api/expenses/', ExpenseAPIView.as_view(), name='api-expenses-list'),
    path('api/expenses/<int:pk>/', ExpenseAPIView.as_view(), name='api-expenses-detail'),
]
