import re

from django import forms

from .models import AdmissionEnquiry, ContactEnquiry


def _validate_phone(value, required=True):
    value = (value or "").strip()
    if not value and not required:
        return value
    if not re.fullmatch(r"\+?[0-9 ]{10,15}", value):
        raise forms.ValidationError("Enter a valid phone number (10 to 15 digits).")
    return value


class AdmissionEnquiryForm(forms.ModelForm):
    class Meta:
        model = AdmissionEnquiry
        fields = ["student_name", "parent_name", "email", "phone", "class_applying_for", "message"]

    def clean_phone(self):
        return _validate_phone(self.cleaned_data["phone"])


class ContactEnquiryForm(forms.ModelForm):
    class Meta:
        model = ContactEnquiry
        fields = ["name", "email", "phone", "subject", "message"]

    def clean_phone(self):
        return _validate_phone(self.cleaned_data.get("phone"), required=False)
