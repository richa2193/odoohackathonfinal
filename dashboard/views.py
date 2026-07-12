from django.http import JsonResponse
from django.views import View
from django.views.generic import TemplateView
from .services import get_dashboard_kpis

class DashboardAPIView(View):
    def get(self, request, *args, **kwargs):
        kpis = get_dashboard_kpis()
        return JsonResponse(kpis)

class DashboardPanelView(TemplateView):
    template_name = 'dashboard/index.html'

    def get(self, request, *args, **kwargs):
        role = getattr(request.user, 'role', 'MANAGER')
        
        if role == 'DRIVER':
            self.template_name = 'dashboard/driver_index.html'
        elif role == 'DISPATCHER':
            self.template_name = 'dashboard/dispatcher_index.html'
        elif role == 'SAFETY':
            self.template_name = 'dashboard/safety_index.html'
        elif role == 'FINANCIAL':
            self.template_name = 'dashboard/financial_index.html'
        else:
            # Admin / Manager default to full dashboard
            self.template_name = 'dashboard/index.html'
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(get_dashboard_kpis())
        return context
