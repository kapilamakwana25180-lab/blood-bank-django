from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Donor, BloodRequest


class DonorForm(forms.ModelForm):
    class Meta:
        model = Donor
        fields = ["full_name", "blood_group", "age", "phone", "city", "last_donated", "available"]
        widgets = {"last_donated": forms.DateInput(attrs={"type": "date"})}

    def clean_age(self):
        age = self.cleaned_data["age"]
        if not 18 <= age <= 65:
            raise forms.ValidationError("Donors must be between 18 and 65 years old.")
        return age


class RequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = ["patient_name", "blood_group", "units", "hospital", "city", "phone"]

    def clean_units(self):
        units = self.cleaned_data["units"]
        if units < 1:
            raise forms.ValidationError("Request at least 1 unit.")
        return units


class SignupForm(UserCreationForm):
    pass
