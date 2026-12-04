from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Column, Layout, Row
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'first_name', 'middle_name', 'last_name', 'age', 'course',
            'email', 'year_level', 'student_id',
        ]
        labels = {
            'first_name': 'First name',
            'middle_name': 'Middle name ',
            'last_name': 'Last name',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_tag = False
        self.helper.layout = Layout(
            Row(
                Column('first_name', css_class='col-md-4'),
                Column('middle_name', css_class='col-md-4'),
                Column('last_name', css_class='col-md-4'),
            ),
            'age', 'course', 'email', 'year_level', 'student_id',
        )

    @staticmethod
    def _clean_person_name(value, label, minimum_letters=1):
        value = ' '.join(value.split())
        allowed_separators = {" ", "'", '’', '-'}
        letter_count = sum(char.isalpha() for char in value)
        if letter_count < minimum_letters:
            raise forms.ValidationError(
                f"{label} must contain at least {minimum_letters} letter"
                f"{'s' if minimum_letters != 1 else ''}."
            )
        if any(not char.isalpha() and char not in allowed_separators for char in value):
            raise forms.ValidationError(
                f"{label} can only contain letters, spaces, apostrophes, and hyphens."
            )
        return value

    def clean_first_name(self):
        return self._clean_person_name(
            self.cleaned_data['first_name'], 'First name', minimum_letters=2
        )

    def clean_last_name(self):
        return self._clean_person_name(self.cleaned_data['last_name'], 'Last name', minimum_letters=2)

    def clean_middle_name(self):
        middle_name = self.cleaned_data.get('middle_name', '')
        if not middle_name.strip():
            return ''
        return self._clean_person_name(middle_name, 'Middle name')

    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 1 or age > 120:
            raise forms.ValidationError("Age must be between 1 and 120.")
        return age

    def clean_year_level(self):
        year_level = self.cleaned_data.get('year_level')
        if year_level is not None and (year_level < 1 or year_level > 4):
            raise forms.ValidationError("Year level must be between 1 and 4.")
        return year_level
