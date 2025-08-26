from django.urls import path
from . import views


urlpatterns=[
    path ('', views.homepage, name='home'),
    path('login/', views.loginpage, name='login'),
    path('logout/', views.logout, name='logout'),
    path('dashboard/', views.dashboard, name= 'dashboard'),
    path('register/', views.register_view, name='register'),
]