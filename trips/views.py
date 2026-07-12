from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from common.mixins import PanelListMixin, PanelFormMixin, PanelDeleteMixin
from common.views import JSONCRUDView
from .models import Trip
from .forms import TripForm


class TripListView(PanelListMixin, ListView):
    model = Trip
    page_title = 'Trips'
    columns = ['#', 'Vehicle', 'Driver', 'Origin', 'Destination', 'Cargo (kg)', 'Status']
    list_url_name = 'trip-list'
    create_url_name = 'trip-create'
    edit_url_name = 'trip-edit'
    delete_url_name = 'trip-delete'

    def get_row_data(self, obj):
        return [
            obj.pk,
            str(obj.vehicle.registration_number),
            f"{obj.driver.first_name} {obj.driver.last_name}",
            obj.origin,
            obj.destination,
            obj.cargo_weight_kg,
            obj.get_status_display(),
        ]


class TripCreateView(PanelFormMixin, CreateView):
    model = Trip
    form_class = TripForm
    page_title = 'Schedule New Trip'
    list_url_name = 'trip-list'
    success_url = reverse_lazy('trip-list')
    success_message = "Trip scheduled successfully."


class TripUpdateView(PanelFormMixin, UpdateView):
    model = Trip
    form_class = TripForm
    page_title = 'Edit Trip'
    list_url_name = 'trip-list'
    success_url = reverse_lazy('trip-list')
    success_message = "Trip updated successfully."


class TripDeleteView(PanelDeleteMixin, DeleteView):
    model = Trip
    list_url_name = 'trip-list'
    success_url = reverse_lazy('trip-list')


class TripAPIView(JSONCRUDView):
    model = Trip
    form_class = TripForm
