from django import forms

from .models import Flower


MAX_IMAGE_BYTES = 2 * 1024 * 1024


class FlowerForm(forms.ModelForm):
    class Meta:
        model = Flower
        fields = ["title", "description", "category", "tags", "image"]
        widgets = {"description": forms.Textarea(attrs={"rows": 6})}

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image and image.size > MAX_IMAGE_BYTES:
            raise forms.ValidationError("圖片大小不可超過 2 MB。")
        return image
