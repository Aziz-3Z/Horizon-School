from django.contrib import admin
from .models import Student, Grade


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'score', 'date')