from datetime import date

from django.db import models


class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    employee_id = models.CharField(
        max_length=20,
        unique=True,
        error_messages={
            'unique': 'A teacher with this employee ID already exists.',
        },
    )
    email = models.EmailField(
        unique=True,
        error_messages={
            'unique': 'A teacher with this email address already exists.',
        },
    )
    department = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=20, blank=True)
    date_hired = models.DateField(default=date.today)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['last_name']

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'

    def __str__(self):
        return f'{self.employee_id} - {self.full_name}'
