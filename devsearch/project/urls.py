from django.contrib import admin
from django.urls import path,include
from django.http import HttpResponse
from django.shortcuts import render

from . import views

''' for general function and url:
# def printHello(request):
#     return HttpResponse("Hello")

# urlpatterns = [
#     path('hello/',printHello),
# ]
'''
# urlpatterns = [
#     path('hello/',views.printHello),
# ]

urlpatterns=[
    path("",views.projects,name='home'),
    path("project/<str:i>",views.project ,name='project'),
    path("createproject",views.create_project,name='createproject'),
    path("update_project/<str:i>",views.update_project,name='updateproject'),
    path("delete_project/<str:i>",views.delete_project,name='deleteproject'),
    ]










