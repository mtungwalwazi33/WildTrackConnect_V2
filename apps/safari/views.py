
from django.shortcuts import render, get_object_or_404
from .models import SafariExperience, SafariPackage


CATEGORY_DETAILS = {
    'GAME_DRIVE': {
        'slug': 'game-drives',
        'title': 'Game Drives',
        'description': 'Explore the African wilderness on professionally guided game drives. Discover elephants, lions, giraffes and other remarkable wildlife.',
        'image': 'https://images.unsplash.com/photo-1516426122078-c23e76319801?auto=format&fit=crop&w=1800&q=90',
    },
    'HUNTING': {
        'slug': 'hunting-experiences',
        'title': 'Hunting Experiences',
        'description': 'Explore professionally guided, legally authorised hunting experiences, subject to applicable wildlife regulations, permits and seasons.',
        'image': 'https://images.unsplash.com/photo-1511497584788-876760111969?auto=format&fit=crop&w=1800&q=90',
    },
    'PHOTOGRAPHY': {
        'slug': 'wildlife-photography',
        'title': 'Wildlife Photography',
        'description': 'Capture the beauty of Africa through guided wildlife and bird photography experiences.',
        'image': 'https://images.unsplash.com/photo-1472396961693-142e6e269027?auto=format&fit=crop&w=1800&q=90',
    },
    'WALKING_SAFARI': {
        'slug': 'walking-safaris',
        'title': 'Walking Safaris',
        'description': 'Experience the wilderness on foot with knowledgeable professional guides.',
        'image': 'https://images.unsplash.com/photo-1511497584788-876760111969?auto=format&fit=crop&w=1800&q=90',
    },
    'BIRD_WATCHING': {
        'slug': 'bird-watching',
        'title': 'Bird Watching',
        'description': 'Discover Africa’s remarkable birdlife in its natural habitats.',
        'image': 'https://images.unsplash.com/photo-1444464666168-49d633b86797?auto=format&fit=crop&w=1800&q=90',
    },
    'CULTURAL': {
        'slug': 'cultural-experiences',
        'title': 'Cultural Experiences',
        'description': 'Connect with local heritage, traditions and communities.',
        'image': 'https://images.unsplash.com/photo-1516026672322-bc52d61a55d5?auto=format&fit=crop&w=1800&q=90',
    },
    'BOAT_SAFARI': {
        'slug': 'boat-safaris',
        'title': 'Boat Safaris',
        'description': 'Explore African waterways and observe wildlife from the water.',
        'image': 'https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=1800&q=90',
    },
}


def safari_list(request):
    experiences = []

    for category_code, category_name in SafariExperience.CATEGORY_CHOICES:
        details = CATEGORY_DETAILS[category_code]

        experiences.append({
            'code': category_code,
            'name': details['title'],
            'description': details['description'],
            'image': details['image'],
            'slug': details['slug'],
            'package_count': SafariPackage.objects.filter(
                category=category_code,
                available=True
            ).count(),
        })

    return render(
        request,
        'safari/safari_list.html',
        {'experiences': experiences}
    )


def safari_category(request, category_slug):
    category_code = None
    category_details = None

    for code, details in CATEGORY_DETAILS.items():
        if details['slug'] == category_slug:
            category_code = code
            category_details = details
            break

    if not category_code:
        from django.http import Http404
        raise Http404('Safari category not found.')

    packages = SafariPackage.objects.filter(
        category=category_code,
        available=True
    )

    return render(
        request,
        'safari/safari_category.html',
        {
            'category': category_details,
            'packages': packages,
        }
    )


def safari_package_detail(request, package_slug):
    package = get_object_or_404(
        SafariPackage,
        slug=package_slug,
        available=True
    )

    category_details = CATEGORY_DETAILS[package.category]

    return render(
        request,
        'safari/safari_package_detail.html',
        {
            'package': package,
            'category': category_details,
        }
    )


# Retain the existing experience detail route for compatibility.
def safari_detail(request, experience_id):
    experience = get_object_or_404(
        SafariExperience,
        id=experience_id,
        available=True
    )

    return render(
        request,
        'safari/safari_detail.html',
        {'experience': experience}
    )


from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404

from .forms import SafariPackageForm
from .models import SafariPackage


def can_manage_safari(user):
    return (
        user.is_authenticated
        and (
            user.is_superuser
            or user.role in ["ADMIN", "SAFARI_OPERATOR"]
        )
    )


@login_required
@user_passes_test(can_manage_safari, login_url="dashboard:home")
def package_management(request):
    packages = SafariPackage.objects.all()

    return render(
        request,
        "safari/package_management.html",
        {"packages": packages},
    )


@login_required
@user_passes_test(can_manage_safari, login_url="dashboard:home")
def package_create(request):
    if request.method == "POST":
        form = SafariPackageForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Safari package created successfully."
            )
            return redirect("safari:package_management")
    else:
        form = SafariPackageForm()

    return render(
        request,
        "safari/package_form.html",
        {
            "form": form,
            "page_title": "Create Safari Package",
            "button_text": "Create Package",
        },
    )


@login_required
@user_passes_test(can_manage_safari, login_url="dashboard:home")
def package_edit(request, package_id):
    package = get_object_or_404(
        SafariPackage,
        id=package_id
    )

    if request.method == "POST":
        form = SafariPackageForm(
            request.POST,
            request.FILES,
            instance=package
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Safari package updated successfully."
            )
            return redirect("safari:package_management")
    else:
        form = SafariPackageForm(instance=package)

    return render(
        request,
        "safari/package_form.html",
        {
            "form": form,
            "package": package,
            "page_title": "Edit Safari Package",
            "button_text": "Save Changes",
        },
    )


@login_required
@user_passes_test(can_manage_safari, login_url="dashboard:home")
def package_delete(request, package_id):
    package = get_object_or_404(
        SafariPackage,
        id=package_id
    )

    if request.method == "POST":
        package.delete()
        messages.success(
            request,
            "Safari package deleted successfully."
        )
        return redirect("safari:package_management")

    return render(
        request,
        "safari/package_confirm_delete.html",
        {"package": package},
    )
