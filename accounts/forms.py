from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from core.models import FarmProfile, FarmType

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(required=False)
    farm_name = forms.CharField(max_length=150, required=True)
    location = forms.CharField(max_length=200, required=False)

    experience_level = forms.ChoiceField(
        choices=FarmProfile.EXPERIENCE_CHOICES,
        required=True
    )

    purpose = forms.ChoiceField(
        choices=FarmProfile.PURPOSE_CHOICES,
        required=True
    )

    farm_types = forms.ModelMultipleChoiceField(
        queryset=FarmType.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=True
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'phone_number',
            'farm_name',
            'location',
            'experience_level',
            'purpose',
            'farm_types',
            'password1',
            'password2',
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.phone_number = self.cleaned_data['phone_number']

        if commit:
            user.save()
            profile = FarmProfile.objects.create(
                user=user,
                farm_name=self.cleaned_data['farm_name'],
                location=self.cleaned_data['location'],
                experience_level=self.cleaned_data['experience_level'],
                purpose=self.cleaned_data['purpose'],
            )
            profile.farm_types.set(self.cleaned_data['farm_types'])

        return user