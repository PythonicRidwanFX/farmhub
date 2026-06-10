from django import forms
from .models import PoultryRecord


class PoultryRecordForm(forms.ModelForm):
    class Meta:
        model = PoultryRecord
        fields = [
            'batch_name',
            'bird_count',
            'feed_used',
            'mortality',
            'egg_production',
            'vaccination',
            'date',
        ]
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }