from django.urls import path
from django.views.generic import TemplateView

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", TemplateView.as_view(template_name="core/about.html"), name="about"),
    path("leadership/", views.leadership, name="leadership"),
    path("academics/", views.academics, name="academics"),
    path("academics/<slug:slug>/", views.level, name="level"),
    path("infrastructure/", TemplateView.as_view(template_name="core/infrastructure.html"), name="infrastructure"),
    path("activities/", TemplateView.as_view(template_name="core/activities.html"), name="activities"),
    path("achievements/", views.achievements, name="achievements"),
    path("gallery/", views.gallery, name="gallery"),
    path("admissions/", views.admissions, name="admissions"),
    path("contact/", views.contact, name="contact"),
    path("news/", views.news_list, name="news_list"),
    path("news/<slug:slug>/", views.news_detail, name="news_detail"),
    path("public-disclosure/", views.disclosure, name="disclosure"),
]
