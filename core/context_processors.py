from django.conf import settings

from .models import SiteSettings


def school(request):
    return {"SCHOOL_NAME": settings.SCHOOL_NAME, "site": SiteSettings.get_solo()}
