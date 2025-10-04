from django import forms
from .models import Country

class CountryForm(forms.ModelForm):
    class Meta:
        model = Country
        fields = ['name', 'abreviation', 'status']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'abreviation': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
}