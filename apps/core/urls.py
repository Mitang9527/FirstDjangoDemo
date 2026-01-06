# urls.py
import views
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('admin/', admin.site.urls),
    path('users/', include('apps.users.urls')),
    path('orders/', include('apps.orders.urls')),
]