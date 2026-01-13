from django.shortcuts import render, get_object_or_404
from .models import Category, Recipe


# Home page (categories view)
def recipes_home(request):
    categories = Category.objects.all()
    return render(request, 'recipes/recipes_home.html', {
        'categories': categories
    })


# All recipes page
def all_recipes(request):
    recipes = Recipe.objects.all()
    return render(request, 'recipes/all_recipes.html', {
        'recipes': recipes
    })


# Category page (recipes by category)
def category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    recipes = Recipe.objects.filter(category=category)
    return render(request, 'recipes/category.html', {
        'category': category,
        'recipes': recipes
    })


# Recipe detail page
def recipe_details(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    ingredients = recipe.ingredients.all()

    # 🔥 User input (number of persons)
    user_persons = request.GET.get('persons')
    multiplier = 1  # default = 1 person

    if user_persons:
        multiplier = float(user_persons) / recipe.base_value
        # base_value = 1, so multiplier = user_persons

    # 🔥 Scale ingredients
    final_ingredients = []
    for ing in ingredients:
        final_ingredients.append({
            'name': ing.name,
            'quantity': round(ing.quantity * multiplier, 2),
            'unit': ing.unit
        })

    # 🔥 Scale nutrition if you want (optional)
    final_calories = round(recipe.calories * multiplier, 2)
    final_protein = round(recipe.protein * multiplier, 2)
    final_carbs = round(recipe.carbs * multiplier, 2)
    final_fat = round(recipe.fat * multiplier, 2)

    return render(request, 'recipes/recipe_details.html', {
        'recipe': recipe,
        'ingredients': final_ingredients,
        'user_persons': user_persons,
        'final_calories': final_calories,
        'final_protein': final_protein,
        'final_carbs': final_carbs,
        'final_fat': final_fat
    })


# 🔥 NEW: Diet Plan View
def diet_plan(request):
    user_goal = request.GET.get('goal')  # 'loss', 'gain', 'neutral'
    user_persons = int(request.GET.get('persons', 1))

    # Filter recipes based on diet_type
    if user_goal == 'loss':
        recipes = Recipe.objects.filter(diet_type='loss')
    elif user_goal == 'gain':
        recipes = Recipe.objects.filter(diet_type='gain')
    else:
        recipes = Recipe.objects.all()

    # Scale ingredients per user_persons
    final_recipes = []
    for recipe in recipes:
        multiplier = user_persons / recipe.base_value
        ingredients = [
            {'name': i.name, 'quantity': round(i.quantity * multiplier, 2), 'unit': i.unit}
            for i in recipe.ingredients.all()
        ]
        final_recipes.append({
            'recipe': recipe,
            'ingredients': ingredients
        })

    return render(request, 'recipes/diet_plan.html', {'recipes': final_recipes})