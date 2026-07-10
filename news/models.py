from django.db import models


class NewsUnit(models.Model):
    class Category(models.TextChoices):
        ANNOUNCEMENT = "公告", "公告"
        UPDATE = "更新", "更新"
        EVENT = "活動", "活動"
        OTHER = "其他", "其他"

    catego = models.CharField("分類", max_length=10, choices=Category.choices)
    nickname = models.CharField("編輯者", max_length=150)
    title = models.CharField("標題", max_length=100)
    message = models.TextField("內容")
    pubtime = models.DateTimeField("更新時間", auto_now=True)
    enabled = models.BooleanField("公開", default=False)
    press = models.PositiveIntegerField("瀏覽次數", default=0)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.title
