from django.urls import path
from . import views

app_name = 'dietplan'

urlpatterns = [
    path('', views.diet_form, name='form'),
    path('result/', views.diet_result, name='result'),
]