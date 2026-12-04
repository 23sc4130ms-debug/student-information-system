from django.db import models

# Create your models here.
class Student(models.Model):
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    email = models.EmailField(default="example@example.com", unique=True)
    year_level = models.IntegerField(default=4)
    student_id = models.CharField(default="23-sc-4130", max_length=20, unique=True)

    @property
    def full_name(self):
        return ' '.join(
            part for part in (self.first_name, self.middle_name, self.last_name) if part
        )

    def __str__(self):
        return f"{self.student_id} - {self.full_name}"
