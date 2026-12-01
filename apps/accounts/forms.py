
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class UserRegistrationForm(UserCreationForm):

    class Meta:
        model = User

        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "phone_number",
        ]

        widgets = {
            "username": forms.TextInput(attrs={
                "placeholder": "Choose a username",
            }),

            "first_name": forms.TextInput(attrs={
                "placeholder": "Enter your first name",
            }),

            "last_name": forms.TextInput(attrs={
                "placeholder": "Enter your last name",
            }),

            "email": forms.EmailInput(attrs={
                "placeholder": "Enter your email address",
            }),

            "phone_number": forms.TextInput(attrs={
                "placeholder": "Enter your phone number",
            }),
        }

    def save(self, commit=True):
        user = super().save(commit=False)

        # Public registrations default to Tourist
        user.role = User.Role.TOURIST

        if commit:
            user.save()

        return user
