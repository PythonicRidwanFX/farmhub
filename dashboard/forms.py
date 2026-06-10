from django import forms


class BeginnerPlannerForm(forms.Form):
    catfish_count = forms.IntegerField(required=False, min_value=0, initial=200)

    poultry_count = forms.IntegerField(required=False, min_value=0, initial=100)
    poultry_type = forms.ChoiceField(
        required=False,
        choices=[
            ('layers', 'Layers (Egg Production)'),
            ('broilers', 'Broilers (Meat Production)'),
        ],
        initial='layers'
    )

    piggery_male_count = forms.IntegerField(required=False, min_value=0, initial=1)
    piggery_female_count = forms.IntegerField(required=False, min_value=0, initial=5)