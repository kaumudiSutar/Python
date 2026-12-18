from django.core.validators import MinValueValidator
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.PositiveIntegerField(
        unique=True,
        validators=[MinValueValidator(1)],
        verbose_name="Roll number",
    )
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=50)

    class Meta:
        ordering = ["roll_no"]
        verbose_name = "Student"
        verbose_name_plural = "Students"

    def __str__(self):
        return f"{self.name} ({self.roll_no})"
