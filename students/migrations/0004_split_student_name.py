from django.db import migrations, models


def split_existing_names(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    for student in Student.objects.all().iterator():
        parts = (student.name or '').strip().split(maxsplit=1)
        student.first_name = parts[0] if parts else ''
        student.last_name = parts[1] if len(parts) > 1 else ''
        student.save(update_fields=['first_name', 'last_name'])


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0003_student_student_id_student_year_level_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='first_name',
            field=models.CharField(max_length=100, null=True),
        ),
        migrations.AddField(
            model_name='student',
            name='last_name',
            field=models.CharField(max_length=100, null=True),
        ),
        migrations.RunPython(split_existing_names, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name='student',
            name='name',
        ),
        migrations.AlterField(
            model_name='student',
            name='first_name',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='student',
            name='last_name',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='student',
            name='year_level',
            field=models.IntegerField(default=4),
        ),
    ]
