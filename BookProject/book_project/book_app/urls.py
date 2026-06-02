from django.contrib import admin
from django.urls import path
from .views import home_page, content_page, profile_page, Marks, add_user

urlpatterns = [
    path('home/', home_page),
    path('content/',content_page),
    path('profile/',profile_page),
    path('marks/',Marks),
    path('user_form/',add_user)
]
