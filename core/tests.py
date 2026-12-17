from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import (
    AdmissionEnquiry, ContactEnquiry, FacultyMember, NewsEvent, Program, SiteSettings, Statistic,
)


class PageTests(TestCase):
    def test_named_pages_load(self):
        names = ["home", "about", "leadership", "academics", "infrastructure", "activities",
                 "achievements", "gallery", "admissions", "contact", "news_list", "disclosure"]
        for name in names:
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_academic_level_pages_load(self):
        for slug in ["pre-primary", "primary", "middle-school", "secondary", "senior-secondary"]:
            with self.subTest(slug=slug):
                self.assertEqual(self.client.get(reverse("level", args=[slug])).status_code, 200)

    def test_unknown_level_returns_404(self):
        self.assertEqual(self.client.get("/academics/bogus/").status_code, 404)

    def test_school_name_on_home_page(self):
        self.assertContains(self.client.get(reverse("home")), "VEDANTA INTERNATIONAL SCHOOL")

    def test_home_page_includes_all_page_sections_and_links(self):
        Program.objects.create(name="STEM Track", description="Hands-on science")
        Statistic.objects.create(label="Years of Excellence", value=25, suffix="+")
        FacultyMember.objects.create(name="Dr. Asha Rao", designation="Principal", category="Leadership")

        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        for name in ["about", "leadership", "academics", "infrastructure", "activities",
                     "achievements", "gallery", "admissions", "contact", "news_list", "disclosure"]:
            with self.subTest(link=name):
                self.assertContains(response, f'href="{reverse(name)}"')
        for slug in ["pre-primary", "primary", "middle-school", "secondary", "senior-secondary"]:
            with self.subTest(level=slug):
                self.assertContains(response, f'href="{reverse("level", args=[slug])}"')
        self.assertContains(response, "STEM Track")
        self.assertContains(response, "Years of Excellence")
        self.assertContains(response, "Dr. Asha Rao")
        self.assertContains(response, 'id="home_admission_email"')
        self.assertContains(response, 'id="home_contact_email"')

    def test_unpublished_news_is_hidden(self):
        item = NewsEvent.objects.create(title="Draft", slug="draft", summary="s", body="b",
                                        published_on=date.today(), is_published=False)
        self.assertEqual(self.client.get(reverse("news_detail", args=[item.slug])).status_code, 404)
        item.is_published = True
        item.save()
        self.assertEqual(self.client.get(reverse("news_detail", args=[item.slug])).status_code, 200)


class FormTests(TestCase):
    def admission_data(self, **overrides):
        data = {"student_name": "Test Student", "parent_name": "Test Parent",
                "email": "parent@example.com", "phone": "+91 98765 43210",
                "class_applying_for": "Primary", "message": ""}
        data.update(overrides)
        return data

    def test_valid_admission_is_saved(self):
        response = self.client.post(reverse("admissions"), self.admission_data())
        self.assertRedirects(response, reverse("admissions"))
        self.assertEqual(AdmissionEnquiry.objects.count(), 1)

    def test_invalid_phone_is_rejected(self):
        response = self.client.post(reverse("admissions"), self.admission_data(phone="12"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(AdmissionEnquiry.objects.count(), 0)

    def test_invalid_email_is_rejected(self):
        response = self.client.post(reverse("admissions"), self.admission_data(email="not-an-email"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(AdmissionEnquiry.objects.count(), 0)

    def test_valid_contact_message_is_saved(self):
        response = self.client.post(reverse("contact"), {
            "name": "Visitor", "email": "visitor@example.com", "phone": "",
            "subject": "Hello", "message": "Hi there",
        })
        self.assertRedirects(response, reverse("contact"))
        self.assertEqual(ContactEnquiry.objects.count(), 1)


class SiteSettingsTests(TestCase):
    def test_hero_heading_is_editable(self):
        settings_obj = SiteSettings.get_solo()
        settings_obj.hero_heading = "Custom Heading Test"
        settings_obj.save()
        self.assertContains(self.client.get(reverse("home")), "Custom Heading Test")

    def test_contact_details_are_shown(self):
        settings_obj = SiteSettings.get_solo()
        settings_obj.phone = "+91 90000 00000"
        settings_obj.save()
        self.assertContains(self.client.get(reverse("contact")), "+91 90000 00000")
