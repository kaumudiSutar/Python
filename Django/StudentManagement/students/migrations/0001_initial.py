from django.db import migrations, models
import django.core.validators


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Student",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100)),
                ("roll_no", models.PositiveIntegerField(unique=True, validators=[django.core.validators.MinValueValidator(1)], verbose_name="Roll number")),
                ("email", models.EmailField(max_length=254, unique=True)),
                ("course", models.CharField(max_length=50)),
            ],
            options={"verbose_name": "Student", "verbose_name_plural": "Students", "ordering": ["roll_no"]},
        ),
    ]
