from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "id": "name-field",
                "required": True,
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "id": "email-field",
                "required": True,
            }),
            "subject": forms.TextInput(attrs={
                "class": "form-control",
                "id": "subject-field",
                "required": True,
            }),
            "message": forms.Textarea(attrs={
                "class": "form-control",
                "id": "message-field",
                "rows": 10,
                "required": True,
            }),
        }