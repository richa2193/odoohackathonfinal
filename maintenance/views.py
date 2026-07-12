from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from common.mixins import PanelListMixin, PanelFormMixin, PanelDeleteMixin
from common.views import JSONCRUDView
from .models import MaintenanceLog
from .forms import MaintenanceLogForm


class MaintenanceListView(PanelListMixin, ListView):
    model = MaintenanceLog
    page_title = 'Maintenance Logs'
    columns = ['#', 'Vehicle', 'Description', 'Cost', 'Start Date', 'End Date', 'Status']
    list_url_name = 'maintenance-list'
    create_url_name = 'maintenance-create'
    edit_url_name = 'maintenance-edit'
    delete_url_name = 'maintenance-delete'

    def get_row_data(self, obj):
        return [
            obj.pk,
            str(obj.vehicle.registration_number),
            obj.description[:50],
            f"${obj.cost}",
            obj.start_date,
            obj.end_date or '—',
            obj.get_status_display(),
        ]


class MaintenanceCreateView(PanelFormMixin, CreateView):
    model = MaintenanceLog
    form_class = MaintenanceLogForm
    page_title = 'Log New Maintenance'
    list_url_name = 'maintenance-list'
    success_url = reverse_lazy('maintenance-list')
    success_message = "Maintenance log created successfully."


class MaintenanceUpdateView(PanelFormMixin, UpdateView):
    model = MaintenanceLog
    form_class = MaintenanceLogForm
    page_title = 'Edit Maintenance Log'
    list_url_name = 'maintenance-list'
    success_url = reverse_lazy('maintenance-list')
    success_message = "Maintenance log updated successfully."


class MaintenanceDeleteView(PanelDeleteMixin, DeleteView):
    model = MaintenanceLog
    list_url_name = 'maintenance-list'
    success_url = reverse_lazy('maintenance-list')


class MaintenanceAPIView(JSONCRUDView):
    model = MaintenanceLog
    form_class = MaintenanceLogForm
