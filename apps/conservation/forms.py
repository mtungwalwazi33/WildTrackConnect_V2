
from django import forms
from .models import (
    WildlifeSpecies,
    WildlifeSighting,
    ConservationProject,
    WildlifePopulationSurvey,
)



class WildlifeSpeciesForm(forms.ModelForm):
    class Meta:
        model = WildlifeSpecies
        fields = [
            "name",
            "scientific_name",
            "category",
            "description",
            "conservation_status",
            "estimated_population",
            "image",
        ]

        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. African Elephant"}),
            "scientific_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Scientific name"}),
            "category": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. Mammal"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "conservation_status": forms.Select(attrs={"class": "form-control"}),
            "estimated_population": forms.NumberInput(attrs={"class": "form-control", "min": 0}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }


class WildlifeSightingForm(forms.ModelForm):
    class Meta:
        model = WildlifeSighting
        fields = [
            "species",
            "location",
            "sighting_date",
            "number_observed",
            "observations",
        ]

        widgets = {
            "species": forms.Select(attrs={"class": "form-control"}),
            "location": forms.TextInput(attrs={"class": "form-control", "placeholder": "Where was it spotted?"}),
            "sighting_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "number_observed": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "observations": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        }


class ConservationProjectForm(forms.ModelForm):
    class Meta:
        model = ConservationProject
        fields = [
            "name",
            "description",
            "location",
            "start_date",
            "end_date",
            "status",
        ]

        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Project name"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "location": forms.TextInput(attrs={"class": "form-control", "placeholder": "Project location"}),
            "start_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "end_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "status": forms.Select(attrs={"class": "form-control"}),
        }
        
        
class WildlifePopulationSurveyForm(forms.ModelForm):
    class Meta:
        model = WildlifePopulationSurvey
        fields = [
            "species",
            "survey_date",
            "location",
            "estimated_population",
            "survey_method",
            "notes",
        ]

        widgets = {
            "species": forms.Select(attrs={
                "class": "form-control"
            }),
            "survey_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "location": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Survey location"
            }),
            "estimated_population": forms.NumberInput(attrs={
                "class": "form-control",
                "min": 0
            }),
            "survey_method": forms.Select(attrs={
                "class": "form-control"
            }),
            "notes": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Additional survey observations"
            }),
        }

