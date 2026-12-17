from django.contrib import messages
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AdmissionEnquiryForm, ContactEnquiryForm
from .models import (
    DisclosureDocument, FacultyMember, GalleryImage, NewsEvent, Program, Statistic, Testimonial,
)


def home(request):
    return render(request, "core/home.html", {
        "levels": LEVELS.items(),
        "programs": Program.objects.all(),
        "members": FacultyMember.objects.filter(is_published=True)[:6],
        "stats": Statistic.objects.all(),
        "gallery_images": GalleryImage.objects.filter(is_published=True)[:6],
        "gallery_categories": GalleryImage.CATEGORY_CHOICES,
        "latest": NewsEvent.objects.filter(is_published=True)[:3],
        "testimonials": Testimonial.objects.filter(is_published=True),
        "documents": DisclosureDocument.objects.filter(is_published=True)[:4],
        "admission_form": AdmissionEnquiryForm(auto_id="home_admission_%s"),
        "contact_form": ContactEnquiryForm(auto_id="home_contact_%s"),
    })


LEVELS = {
    "pre-primary": "Pre-Primary",
    "primary": "Primary",
    "middle-school": "Middle School",
    "secondary": "Secondary",
    "senior-secondary": "Senior Secondary",
}


def level(request, slug):
    if slug not in LEVELS:
        raise Http404
    return render(request, "core/level.html", {"level": LEVELS[slug], "slug": slug})


def leadership(request):
    return render(request, "core/leadership.html", {
        "members": FacultyMember.objects.filter(is_published=True),
    })


def academics(request):
    return render(request, "core/academics.html", {
        "levels": LEVELS.items(),
        "programs": Program.objects.all(),
    })


def admissions(request):
    if request.method == "POST":
        form = AdmissionEnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you. Your admission enquiry has been received.")
            return redirect("admissions")
        messages.error(request, "Please correct the errors below.")
    else:
        form = AdmissionEnquiryForm()
    return render(request, "core/admissions.html", {"form": form})


def contact(request):
    if request.method == "POST":
        form = ContactEnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you. We will get back to you soon.")
            return redirect("contact")
        messages.error(request, "Please correct the errors below.")
    else:
        form = ContactEnquiryForm()
    return render(request, "core/contact.html", {"form": form})


def news_list(request):
    return render(request, "core/news_list.html", {
        "items": NewsEvent.objects.filter(is_published=True),
    })


def news_detail(request, slug):
    item = get_object_or_404(NewsEvent, slug=slug, is_published=True)
    return render(request, "core/news_detail.html", {"item": item})


def gallery(request):
    return render(request, "core/gallery.html", {
        "images": GalleryImage.objects.filter(is_published=True),
        "categories": GalleryImage.CATEGORY_CHOICES,
    })


def achievements(request):
    return render(request, "core/achievements.html", {"stats": Statistic.objects.all()})


def disclosure(request):
    return render(request, "core/disclosure.html", {
        "documents": DisclosureDocument.objects.filter(is_published=True),
    })
