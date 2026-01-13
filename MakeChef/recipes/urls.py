from django.urls import path
from . import views

app_name = 'recipes'

urlpatterns = [
    path('', views.recipes_home, name='home'), 
    path('all', views.all_recipes, name='all_recipes'),
    path('diet-plan/', views.diet_plan, name='diet_plan'),
    path('category/<int:category_id>/', views.category, name='category'),
    path('recipe/<int:recipe_id>/', views.recipe_details, name='recipe_details'),
]