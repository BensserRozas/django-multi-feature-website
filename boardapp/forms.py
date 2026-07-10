from captcha.fields import CaptchaField
from django import forms

from .models import BoardUnit


class BoardPostForm(forms.ModelForm):
    captcha = CaptchaField(label="驗證碼")

    class Meta:
        model = BoardUnit
        fields = ["btitle", "bname", "bgender", "bemail", "bcontent"]
        widgets = {
            "bgender": forms.RadioSelect,
            "bcontent": forms.Textarea(attrs={"rows": 5}),
        }
