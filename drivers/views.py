from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from common.mixins import PanelListMixin, PanelFormMixin, PanelDeleteMixin
from common.views import JSONCRUDView
from .models import Driver
from .forms import DriverForm


class DriverListView(PanelListMixin, ListView):
    model = Driver
    page_title = 'Drivers'
    columns = ['Name', 'License No.', 'License Expiry', 'Status', 'Expired?']
    list_url_name = 'driver-list'
    create_url_name = 'driver-create'
    edit_url_name = 'driver-edit'
    delete_url_name = 'driver-delete'

    def get_row_data(self, obj):
        return [
            f"{obj.first_name} {obj.last_name}",
            obj.license_number,
            obj.license_expiry_date,
            obj.get_status_display(),
            'Yes ⚠️' if obj.is_license_expired else 'No ✅',
        ]


class DriverCreateView(PanelFormMixin, CreateView):
    model = Driver
    form_class = DriverForm
    page_title = 'Add New Driver'
    list_url_name = 'driver-list'
    success_url = reverse_lazy('driver-list')
    success_message = "Driver added successfully."


class DriverUpdateView(PanelFormMixin, UpdateView):
    model = Driver
    form_class = DriverForm
    page_title = 'Edit Driver'
    list_url_name = 'driver-list'
    success_url = reverse_lazy('driver-list')
    success_message = "Driver updated successfully."


class DriverDeleteView(PanelDeleteMixin, DeleteView):
    model = Driver
    list_url_name = 'driver-list'
    success_url = reverse_lazy('driver-list')


class DriverAPIView(JSONCRUDView):
    model = Driver
    form_class = DriverForm
