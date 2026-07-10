from django.db import models


class Student(models.Model):
    class Sex(models.TextChoices):
        MALE = "M", "男"
        FEMALE = "F", "女"
        OTHER = "O", "其他／不透露"

    stdName = models.CharField("姓名", max_length=50)
    stdID = models.CharField("示範編號", max_length=20, unique=True)
    stdSex = models.CharField("性別", max_length=2, choices=Sex.choices, default=Sex.OTHER)
    stdBirth = models.DateField("生日", null=True, blank=True)
    stdPhone = models.CharField("電話", max_length=50, blank=True, default="")

    class Meta:
        ordering = ["stdID"]
        db_table = "students_student"

    def __str__(self):
        return self.stdName
