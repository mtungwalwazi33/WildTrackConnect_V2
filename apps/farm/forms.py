
from django import forms

from .models import Farm, Habitat, WildlifeMonitoring


class FarmForm(forms.ModelForm):
    class Meta:
        model = Farm
        fields = [
            "name",
            "owner",
            "manager",
            "location",
            "district",
            "province",
            "area_hectares",
            "description",
            "established_date",
            "image",
            "is_active",
        ]

        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "location": forms.TextInput(attrs={"class": "form-control"}),
            "district": forms.TextInput(attrs={"class": "form-control"}),
            "province": forms.TextInput(attrs={"class": "form-control"}),
            "area_hectares": forms.NumberInput(attrs={
                "class": "form-control", "step": "0.01"
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control", "rows": 4
            }),
            "established_date": forms.DateInput(attrs={
                "class": "form-control", "type": "date"
            }),
            "image": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
        }


class HabitatForm(forms.ModelForm):
    class Meta:
        model = Habitat
        fields = [
            "name",
            "habitat_type",
            "area_hectares",
            "description",
            "condition",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter habitat name",
            }),
            "area_hectares": forms.NumberInput(attrs={
                "class": "form-control",
                "step": "0.01",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
            }),
            "condition": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Describe habitat condition",
            }),
        }


class WildlifeMonitoringForm(forms.ModelForm):
    class Meta:
        model = WildlifeMonitoring
        fields = [
            "species",
            "habitat",
            "population_count",
            "monitoring_date",
            "observation_notes",
        ]

        widgets = {
            "species": forms.Select(attrs={
                "class": "form-control",
            }),
            "habitat": forms.Select(attrs={
                "class": "form-control",
            }),
            "population_count": forms.NumberInput(attrs={
                "class": "form-control",
                "min": 0,
            }),
            "monitoring_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
            }),
            "observation_notes": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Describe the wildlife observed, location, behaviour, and other relevant details.",
            }),
        }

    def __init__(self, *args, farm=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["habitat"].required = False
        self.fields["habitat"].queryset = Habitat.objects.none()

        if farm is not None:
            self.fields["habitat"].queryset = Habitat.objects.filter(
                farm=farm
            )
