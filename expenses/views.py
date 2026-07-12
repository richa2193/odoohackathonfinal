from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from common.mixins import PanelListMixin, PanelFormMixin, PanelDeleteMixin
from common.views import JSONCRUDView
from .models import Expense
from .forms import ExpenseForm


class ExpenseListView(PanelListMixin, ListView):
    model = Expense
    page_title = 'Expenses'
    columns = ['#', 'Date', 'Category', 'Amount', 'Vehicle', 'Description']
    list_url_name = 'expense-list'
    create_url_name = 'expense-create'
    edit_url_name = 'expense-edit'
    delete_url_name = 'expense-delete'

    def get_row_data(self, obj):
        return [
            obj.pk,
            obj.date,
            obj.get_category_display(),
            f"${obj.amount}",
            obj.vehicle.registration_number if obj.vehicle else '—',
            obj.description[:50] if obj.description else '—',
        ]


class ExpenseCreateView(PanelFormMixin, CreateView):
    model = Expense
    form_class = ExpenseForm
    page_title = 'Log New Expense'
    list_url_name = 'expense-list'
    success_url = reverse_lazy('expense-list')
    success_message = "Expense logged successfully."


class ExpenseUpdateView(PanelFormMixin, UpdateView):
    model = Expense
    form_class = ExpenseForm
    page_title = 'Edit Expense'
    list_url_name = 'expense-list'
    success_url = reverse_lazy('expense-list')
    success_message = "Expense updated successfully."


class ExpenseDeleteView(PanelDeleteMixin, DeleteView):
    model = Expense
    list_url_name = 'expense-list'
    success_url = reverse_lazy('expense-list')


class ExpenseAPIView(JSONCRUDView):
    model = Expense
    form_class = ExpenseForm
