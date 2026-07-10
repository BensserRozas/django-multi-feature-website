from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["stdName", "stdID", "stdSex", "stdBirth", "stdPhone"]
        widgets = {"stdBirth": forms.DateInput(attrs={"type": "date"})}
