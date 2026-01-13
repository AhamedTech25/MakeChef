from django.shortcuts import render
from .utils import calculate_bmr, calculate_daily_calories
from recipes.models import Recipe

def diet_form(request):
    return render(request, 'dietplan/form.html')

def diet_result(request):
    if request.method == 'POST':
        age = int(request.POST['age'])
        height = float(request.POST['height'])
        weight = float(request.POST['weight'])
        gender = request.POST['gender']
        goal = request.POST['goal']

        bmr = calculate_bmr(weight, height, age, gender)
        daily_calories = calculate_daily_calories(bmr, goal)

        # Food recommendation logic
        if goal == 'loss':
            recipes = Recipe.objects.filter(calories__lte=300).order_by('-protein')
        elif goal == 'gain':
            recipes = Recipe.objects.filter(calories__gte=500).order_by('-protein')
        else:
            recipes = Recipe.objects.filter(calories__range=(300, 500)).order_by('-protein')

        return render(request, 'dietplan/result.html', {
            'daily_calories': round(daily_calories),
            'recipes': recipes,
            'goal': goal
        })
    return render(request, 'dietplan/form.html')