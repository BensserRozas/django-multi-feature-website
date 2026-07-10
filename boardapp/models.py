from django.db import models


class BoardUnit(models.Model):
    class Gender(models.TextChoices):
        MALE = "M", "男"
        FEMALE = "F", "女"
        OTHER = "O", "其他／不透露"

    bname = models.CharField("姓名", max_length=20)
    bgender = models.CharField(
        "性別", max_length=2, choices=Gender.choices, default=Gender.OTHER
    )
    btitle = models.CharField("標題", max_length=100)
    bcontent = models.TextField("留言內容")
    btime = models.DateTimeField("更新時間", auto_now=True)
    bemail = models.EmailField("Email（不公開）", max_length=100, blank=True, default="")
    bresponse = models.TextField("站方回覆", blank=True, default="")

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.btitle
