from django import forms
from .models import CatfishRecord


class CatfishRecordForm(forms.ModelForm):
    class Meta:
        model = CatfishRecord
        fields = [
            'pond_name',
            'fish_count',
            'feed_used',
            'water_status',
            'mortality',
            'average_weight',
            'harvest_ready',
            'date',
        ]
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }