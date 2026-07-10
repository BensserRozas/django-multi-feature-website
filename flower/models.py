from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    title = models.CharField("名稱", max_length=255)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.title


class Tag(models.Model):
    title = models.CharField("名稱", max_length=255)

    def __str__(self):
        return self.title


class Flower(models.Model):
    title = models.CharField("名稱", max_length=255)
    description = models.TextField("敘述")
    slug = models.SlugField(max_length=280, unique=True, blank=True, allow_unicode=True)
    category = models.ForeignKey(
        Category, null=True, on_delete=models.PROTECT, related_name="flowers"
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name="flowers")
    image = models.ImageField("圖片", blank=True, upload_to="flowers/")

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        base = slugify(self.title, allow_unicode=True) or "flower"
        candidate = base
        suffix = 2
        queryset = Flower.objects.exclude(pk=self.pk)
        while queryset.filter(slug=candidate).exists():
            candidate = f"{base}-{suffix}"
            suffix += 1
        self.slug = candidate
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("flowers:detail", kwargs={"slug": self.slug})
