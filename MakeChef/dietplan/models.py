from django.db import models
from django.contrib.auth.models import User

class DietProfile(models.Model):
    GOAL_CHOICES = (
        ('loss', 'Weight Loss'),
        ('gain', 'Weight Gain'),
        ('maintain', 'Maintain'),
    )

    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    age = models.IntegerField()
    height = models.FloatField(help_text="cm")
    weight = models.FloatField(help_text="kg")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    goal = models.CharField(max_length=20, choices=GOAL_CHOICES)

    def __str__(self):
        return f"Diet Plan - {self.goal}"