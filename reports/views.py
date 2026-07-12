import csv
from django.http import HttpResponse
from django.views import View
from expenses.services import get_operational_cost
from vehicles.models import Vehicle

class FleetReportCSVView(View):
    def get(self, request, *args, **kwargs):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="fleet_report.csv"'

        writer = csv.writer(response)
        writer.writerow(['Registration', 'Make', 'Model', 'Status', 'Operational Cost'])

        vehicles = Vehicle.objects.all()
        for v in vehicles:
            cost = get_operational_cost(v.id)
            writer.writerow([v.registration_number, v.make, v.model, v.get_status_display(), cost])

        return response
