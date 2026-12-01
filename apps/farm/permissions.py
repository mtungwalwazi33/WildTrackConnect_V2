
from .models import Farm


def get_accessible_farms(user):

    if user.is_superuser or user.is_staff:
        return Farm.objects.all()

    role = getattr(user, "role", None)

    if role == "FARM_OWNER":
        return Farm.objects.filter(owner=user)

    if role == "FARM_MANAGER":
        return Farm.objects.filter(manager=user)

    return Farm.objects.none()


def can_manage_farm(user, farm):

    if user.is_superuser or user.is_staff:
        return True

    role = getattr(user, "role", None)

    if role == "FARM_OWNER":
        return farm.owner_id == user.id

    if role == "FARM_MANAGER":
        return farm.manager_id == user.id

    return False
