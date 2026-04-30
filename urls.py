from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.shortcuts import redirect
import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('students/', include('students.urls')),
    path('subjects/', include('subjects.urls')),
    path('enrollments/', include('enrollments.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='dashboard'), name='logout'),
    path('register/', views.register, name='register'),
    path('', lambda request: redirect('dashboard'), name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
]