from django import forms
from django.utils import timezone

from crispy_forms.helper import FormHelper
from crispy_forms.layout import Column, Layout, Row

from .models import Teacher


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = [
            'first_name',
            'last_name',
            'employee_id',
            'email',
            'department',
            'specialization',
            'contact_number',
            'date_hired',
            'is_active',
        ]
        widgets = {
            'employee_id': forms.TextInput(attrs={
                'placeholder': 'SC-001',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'teacher@example.com',
            }),
            'contact_number': forms.TextInput(attrs={
                'placeholder': '0912 345 6789',
            }),
            'date_hired': forms.DateInput(attrs={'type': 'date'}),
        }
        error_messages = {
            'employee_id': {
                'unique': 'A teacher with this employee ID already exists.',
            },
            'email': {
                'unique': 'A teacher with this email address already exists.',
            },
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_tag = False
        self.helper.layout = Layout(
            Row(
                Column('first_name', css_class='col-md-6'),
                Column('last_name', css_class='col-md-6'),
            ),
            Row(
                Column('employee_id', css_class='col-md-6'),
                Column('email', css_class='col-md-6'),
            ),
            Row(
                Column('department', css_class='col-md-6'),
                Column('specialization', css_class='col-md-6'),
            ),
            Row(
                Column('contact_number', css_class='col-md-6'),
                Column('date_hired', css_class='col-md-6'),
            ),
            'is_active',
        )

    @staticmethod
    def _clean_name(value, label):
        value = ' '.join(value.split())
        letter_count = sum(character.isalpha() for character in value)
        if letter_count < 2:
            raise forms.ValidationError(
                f'{label} must contain at least 2 letters.'
            )
        if any(not character.isalpha() and character not in " '-’" for character in value):
            raise forms.ValidationError(
                f'{label} can only contain letters, spaces, apostrophes, and hyphens.'
            )
        return value

    def clean_first_name(self):
        return self._clean_name(self.cleaned_data['first_name'], 'First name')

    def clean_last_name(self):
        return self._clean_name(self.cleaned_data['last_name'], 'Last name')

    def clean_employee_id(self):
        employee_id = self.cleaned_data['employee_id'].strip()
        matching_teachers = Teacher.objects.filter(employee_id__iexact=employee_id)
        if self.instance.pk:
            matching_teachers = matching_teachers.exclude(pk=self.instance.pk)
        if matching_teachers.exists():
            raise forms.ValidationError(
                'A teacher with this employee ID already exists.'
            )
        return employee_id

    def clean_contact_number(self):
        contact_number = self.cleaned_data.get('contact_number', '').strip()
        if any(character not in '0123456789 +-' for character in contact_number):
            raise forms.ValidationError(
                'Contact number may contain only digits, spaces, +, and -.'
            )
        return contact_number

    def clean_date_hired(self):
        date_hired = self.cleaned_data['date_hired']
        if date_hired > timezone.localdate():
            raise forms.ValidationError('Date hired cannot be in the future.')
        return date_hired
