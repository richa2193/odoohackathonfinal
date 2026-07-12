from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from common.mixins import PanelListMixin, PanelFormMixin, PanelDeleteMixin
from common.views import JSONCRUDView
from .models import FuelLog
from .forms import FuelLogForm


class FuelListView(PanelListMixin, ListView):
    model = FuelLog
    page_title = 'Fuel Logs'
    columns = ['#', 'Vehicle', 'Date', 'Quantity (L)', 'Cost', 'Distance (km)']
    list_url_name = 'fuel-list'
    create_url_name = 'fuel-create'
    edit_url_name = 'fuel-edit'
    delete_url_name = 'fuel-delete'

    def get_row_data(self, obj):
        return [
            obj.pk,
            str(obj.vehicle.registration_number),
            obj.date,
            obj.quantity_liters,
            f"${obj.cost}",
            obj.distance_traveled_km,
        ]


class FuelCreateView(PanelFormMixin, CreateView):
    model = FuelLog
    form_class = FuelLogForm
    page_title = 'Log Fuel Entry'
    list_url_name = 'fuel-list'
    success_url = reverse_lazy('fuel-list')
    success_message = "Fuel log added successfully."


class FuelUpdateView(PanelFormMixin, UpdateView):
    model = FuelLog
    form_class = FuelLogForm
    page_title = 'Edit Fuel Log'
    list_url_name = 'fuel-list'
    success_url = reverse_lazy('fuel-list')
    success_message = "Fuel log updated successfully."


class FuelDeleteView(PanelDeleteMixin, DeleteView):
    model = FuelLog
    list_url_name = 'fuel-list'
    success_url = reverse_lazy('fuel-list')


class FuelAPIView(JSONCRUDView):
    model = FuelLog
    form_class = FuelLogForm
