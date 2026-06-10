from django import forms
from .models import PiggeryRecord


class PiggeryRecordForm(forms.ModelForm):
    class Meta:
        model = PiggeryRecord
        fields = [
            'pen_name',
            'pig_count',
            'feed_used',
            'breeding_status',
            'health_status',
            'average_weight',
            'date',
        ]
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }