# urls.py
from apps.core import views
from django.urls import path


urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('index/', views.home, name='index'),
]