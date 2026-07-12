from django import forms
from .models import Vehicle

class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = '__all__'

    def clean_registration_number(self):
        reg = self.cleaned_data.get('registration_number')
        if reg:
            return reg.upper()
        return reg
