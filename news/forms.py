from django import forms

from .models import NewsUnit


class NewsForm(forms.ModelForm):
    class Meta:
        model = NewsUnit
        fields = ["catego", "title", "message", "enabled"]
        widgets = {"message": forms.Textarea(attrs={"rows": 10})}
