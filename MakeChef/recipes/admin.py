from django.contrib import admin
from .models import Category, Recipe, Ingredient, Step


class IngredientInline(admin.TabularInline):
    model = Ingredient
    extra = 1


class StepInline(admin.TabularInline):
    model = Step
    extra = 1


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'base_type',
        'base_value',
        'base_unit',
        'is_veg'
    )
    list_filter = ('category', 'base_type', 'is_veg')
    search_fields = ('name',)
    inlines = [IngredientInline, StepInline]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)