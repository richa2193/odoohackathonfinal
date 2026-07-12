import json
from django.views import View
from django.http import JsonResponse
from django.forms.models import model_to_dict
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

@method_decorator(csrf_exempt, name='dispatch')
class JSONCRUDView(View):
    model = None
    form_class = None

    def get(self, request, pk=None, *args, **kwargs):
        if pk:
            try:
                obj = self.model.objects.get(pk=pk)
                return JsonResponse(self.serialize(obj))
            except self.model.DoesNotExist:
                return JsonResponse({'error': 'Not found'}, status=404)
        else:
            objs = self.model.objects.all()
            return JsonResponse([self.serialize(obj) for obj in objs], safe=False)

    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
            
        form = self.form_class(data)
        if form.is_valid():
            obj = form.save()
            return JsonResponse(self.serialize(obj), status=201)
        return JsonResponse({'errors': form.errors}, status=400)

    def put(self, request, pk=None, *args, **kwargs):
        if not pk:
            return JsonResponse({'error': 'Method not allowed'}, status=405)
        try:
            obj = self.model.objects.get(pk=pk)
            data = json.loads(request.body)
            form = self.form_class(data, instance=obj)
            if form.is_valid():
                obj = form.save()
                return JsonResponse(self.serialize(obj))
            return JsonResponse({'errors': form.errors}, status=400)
        except self.model.DoesNotExist:
            return JsonResponse({'error': 'Not found'}, status=404)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

    def delete(self, request, pk=None, *args, **kwargs):
        if not pk:
            return JsonResponse({'error': 'Method not allowed'}, status=405)
        try:
            obj = self.model.objects.get(pk=pk)
            obj.delete()
            return JsonResponse({'message': 'Deleted successfully'}, status=204)
        except self.model.DoesNotExist:
            return JsonResponse({'error': 'Not found'}, status=404)

    def serialize(self, obj):
        # By default model_to_dict is good enough, but for related fields we might just want their IDs.
        return model_to_dict(obj)
