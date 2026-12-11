from django import forms
from .models import Inspection


class InspectionForm(forms.ModelForm):
    class Meta:
        model = Inspection
        fields = ['site_name', 'inspection_type', 'description', 'access_code']