from django.contrib import admin

from .models import (
    AdmissionEnquiry, ContactEnquiry, DisclosureDocument, FacultyMember, GalleryImage, NewsEvent,
    Program, SiteSettings, Statistic, Testimonial,
)


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ("name", "order")
    list_editable = ("order",)


@admin.register(NewsEvent)
class NewsEventAdmin(admin.ModelAdmin):
    list_display = ("title", "is_event", "event_date", "published_on", "is_published")
    list_editable = ("is_published",)
    prepopulated_fields = {"slug": ("title",)}


@admin.register(AdmissionEnquiry)
class AdmissionEnquiryAdmin(admin.ModelAdmin):
    list_display = ("student_name", "parent_name", "class_applying_for", "phone", "created_at")
    list_filter = ("class_applying_for",)
    search_fields = ("student_name", "parent_name", "email", "phone")
    readonly_fields = ("created_at",)


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "subject", "email", "created_at")
    search_fields = ("name", "email", "subject")
    readonly_fields = ("created_at",)


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_published", "order")
    list_filter = ("category", "is_published")
    list_editable = ("is_published", "order")


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ("label", "value", "suffix", "order")
    list_editable = ("value", "order")


@admin.register(DisclosureDocument)
class DisclosureDocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "published_on", "is_published")
    list_editable = ("is_published",)


@admin.register(FacultyMember)
class FacultyMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "designation", "category", "order", "is_published")
    list_filter = ("category", "is_published")
    list_editable = ("order", "is_published")


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("author_name", "relation", "order", "is_published")
    list_filter = ("relation", "is_published")
    list_editable = ("order", "is_published")


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
