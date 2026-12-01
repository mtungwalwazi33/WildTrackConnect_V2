
from django import forms
from .models import SafariPackage


class SafariPackageForm(forms.ModelForm):
    class Meta:
        model = SafariPackage
        fields = [
            "category",
            "name",
            "description",
            "location",
            "duration",
            "price",
            "available",
            "image",
            "highlights",
            "important_information",
        ]

        widgets = {
            "category": forms.Select(attrs={
                "class": "form-control",
            }),
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter package name",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "Describe this safari package",
            }),
            "location": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "e.g. Hwange, Zimbabwe",
            }),
            "duration": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "e.g. 3 hours",
            }),
            "price": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0",
                "step": "0.01",
                "placeholder": "Enter price",
            }),
            "available": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),
            "image": forms.ClearableFileInput(attrs={
                "class": "form-control",
                "accept": "image/*",
            }),
            "highlights": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Enter package highlights",
            }),
            "important_information": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Enter important visitor information",
            }),
        }

    def clean_price(self):
        price = self.cleaned_data["price"]

        if price < 0:
            raise forms.ValidationError(
                "The package price cannot be negative."
            )

        return price
