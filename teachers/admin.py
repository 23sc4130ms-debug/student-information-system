from django.contrib import admin

from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        'employee_id',
        'first_name',
        'last_name',
        'department',
        'specialization',
        'email',
        'is_active',
    )
    search_fields = (
        'employee_id',
        'first_name',
        'last_name',
        'email',
        'department',
        'specialization',
    )
    list_filter = ('is_active', 'department', 'specialization', 'date_hired')
