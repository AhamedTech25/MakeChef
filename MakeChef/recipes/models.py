from django.db import models
import os


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Recipe(models.Model):
    BASE_TYPE_CHOICES = (
        ('servings', 'Servings'),
        ('weight', 'Weight'),
        ('item', 'Item'),
        ('volume', 'Volume'),
    )

    DIET_TYPE_CHOICES = (
        ('loss', 'Weight Loss'),
        ('gain', 'Weight Gain'),
        ('neutral', 'Neutral'),
    )

    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    # ✅ Image (per recipe)
    image = models.ImageField(
        upload_to='recipes/',
        blank=True,
        null=True
    )

    description = models.TextField()

    base_type = models.CharField(
        max_length=10,
        choices=BASE_TYPE_CHOICES,
        default='servings'
    )
    base_value = models.FloatField(default=1)
    base_unit = models.CharField(max_length=20, default='persons')

    calories = models.IntegerField(default=0)
    protein = models.FloatField(default=0)
    carbs = models.FloatField(default=0)
    fat = models.FloatField(default=0)

    is_veg = models.BooleanField(default=True)

    diet_type = models.CharField(
        max_length=10,
        choices=DIET_TYPE_CHOICES,
        default='neutral'
    )

    @property
    def image_exists(self):
        return bool(self.image and os.path.exists(self.image.path))

    def __str__(self):
        return self.name


class Ingredient(models.Model):
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='ingredients'
    )
    name = models.CharField(max_length=100)
    quantity = models.FloatField()
    unit = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} ({self.recipe.name})"


class Step(models.Model):
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='steps'
    )
    step_number = models.IntegerField()
    description = models.TextField()

    def __str__(self):
        return f"{self.recipe.name} - Step {self.step_number}"