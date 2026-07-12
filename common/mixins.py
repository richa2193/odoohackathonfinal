from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin


class PanelListMixin:
    """
    Mixin that attaches row_data and action URLs to each object for rendering in the generic list template.
    Subclasses must define: columns, row_attrs (list of attribute names), list_url_name, create_url_name, edit_url_name, delete_url_name.
    """
    template_name = 'panel/list.html'

    def get_row_data(self, obj):
        return [getattr(obj, attr, '') for attr in self.row_attrs]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = self.page_title
        context['columns'] = self.columns
        context['create_url'] = reverse_lazy(self.create_url_name)

        obj_list = []
        for obj in context['object_list']:
            obj.row_data = self.get_row_data(obj)
            obj.edit_url = reverse_lazy(self.edit_url_name, kwargs={'pk': obj.pk})
            obj.delete_url = reverse_lazy(self.delete_url_name, kwargs={'pk': obj.pk})
            obj_list.append(obj)
        context['object_list'] = obj_list
        return context


class PanelFormMixin(SuccessMessageMixin):
    template_name = 'panel/form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = self.page_title
        context['cancel_url'] = reverse_lazy(self.list_url_name)
        return context


class PanelDeleteMixin(SuccessMessageMixin):
    template_name = 'panel/confirm_delete.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cancel_url'] = reverse_lazy(self.list_url_name)
        return context

    def get_success_url(self):
        messages.success(self.request, "Record deleted successfully.")
        return reverse_lazy(self.list_url_name)
