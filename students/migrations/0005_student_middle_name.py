from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0004_split_student_name'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='middle_name',
            field=models.CharField(blank=True, max_length=100),
        ),
    ]
