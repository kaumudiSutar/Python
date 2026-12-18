from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll_no", "name", "email", "course")
    search_fields = ("name", "email", "course")
    list_filter = ("course",)
    ordering = ("roll_no",)
