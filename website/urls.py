from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('about/', views.about, name='about'),

    path('skillks/', views.skills, name='skills'),

    path('projects/', views.projects, name='projects'),
]