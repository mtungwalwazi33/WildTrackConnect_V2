
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UserRegistrationForm


def register_view(request):

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            messages.success(
                request,
                "Your WildTrackConnect account has been created successfully. Please log in."
            )

            return redirect("accounts:login")

    else:
        form = UserRegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form}
    )
