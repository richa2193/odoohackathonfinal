from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from common.mixins import PanelListMixin, PanelFormMixin, PanelDeleteMixin
from common.views import JSONCRUDView
from .models import Vehicle
from .forms import VehicleForm


# --- HTML Panel Views ---

class VehicleListView(PanelListMixin, ListView):
    model = Vehicle
    page_title = 'Vehicles'
    columns = ['Reg. Number', 'Make', 'Model', 'Year', 'Capacity (kg)', 'Status']
    row_attrs = ['registration_number', 'make', 'model', 'year', 'capacity_kg', 'get_status_display']
    list_url_name = 'vehicle-list'
    create_url_name = 'vehicle-create'
    edit_url_name = 'vehicle-edit'
    delete_url_name = 'vehicle-delete'

    def get_row_data(self, obj):
        return [
            obj.registration_number,
            obj.make,
            obj.model,
            obj.year,
            obj.capacity_kg,
            obj.get_status_display(),
        ]


class VehicleCreateView(PanelFormMixin, CreateView):
    model = Vehicle
    form_class = VehicleForm
    page_title = 'Add New Vehicle'
    list_url_name = 'vehicle-list'
    success_url = reverse_lazy('vehicle-list')
    success_message = "Vehicle added successfully."


class VehicleUpdateView(PanelFormMixin, UpdateView):
    model = Vehicle
    form_class = VehicleForm
    page_title = 'Edit Vehicle'
    list_url_name = 'vehicle-list'
    success_url = reverse_lazy('vehicle-list')
    success_message = "Vehicle updated successfully."


class VehicleDeleteView(PanelDeleteMixin, DeleteView):
    model = Vehicle
    list_url_name = 'vehicle-list'
    success_url = reverse_lazy('vehicle-list')


# --- JSON API Views ---
class VehicleAPIView(JSONCRUDView):
    model = Vehicle
    form_class = VehicleForm
