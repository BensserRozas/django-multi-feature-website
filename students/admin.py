from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("stdName", "stdID", "stdSex")
    list_filter = ("stdSex",)
    search_fields = ("stdName", "stdID")
