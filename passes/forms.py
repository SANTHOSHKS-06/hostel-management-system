from django import forms
from .models import PassRequest

class PassRequestForm(forms.ModelForm):
    class Meta:
        model = PassRequest
        fields = ['pass_type', 'reason', 'destination', 'departure_date', 'return_deadline']
        widgets = {
            'pass_type':       forms.Select(attrs={'class': 'form-input'}),
            'reason':          forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
            'destination':     forms.TextInput(attrs={'class': 'form-input'}),
            'departure_date':  forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'return_deadline': forms.DateTimeInput(attrs={'class': 'form-input', 'type': 'datetime-local'}),
        }