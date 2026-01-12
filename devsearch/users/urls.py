from django.contrib import admin
from django.urls import path,include
from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
from django.conf.urls.static import static

from . import views

urlpatterns=[
    path("",views.profiles,name='profiles'),
    path("profile/<str:pk>",views.userprofile,name='userprofile'),
    path("login",views.loginUser,name='login'),
    path('logout',views.logoutUser,name='logout'),
    path('register',views.registerUser,name='register'),
    
]
    
    
