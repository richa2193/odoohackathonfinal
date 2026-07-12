from django import forms
from .models import Driver
from django.core.exceptions import ValidationError

class DriverForm(forms.ModelForm):
    class Meta:
        model = Driver
        fields = '__all__'

    def clean_license_number(self):
        license_num = self.cleaned_data.get('license_number')
        if license_num:
            return license_num.upper()
        return license_num
