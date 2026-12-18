from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "roll_no", "email", "course"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Enter full name", "autofocus": True}),
            "roll_no": forms.NumberInput(attrs={"placeholder": "e.g. 101", "min": 1}),
            "email": forms.EmailInput(attrs={"placeholder": "student@example.com"}),
            "course": forms.TextInput(attrs={"placeholder": "e.g. BCA, MCA, B.Sc."}),
        }
        help_texts = {
            "roll_no": "Each student must have a unique roll number.",
            "email": "Each student must have a unique email address.",
        }
