"""
URL configuration for construction project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('',views.home_page,name='index'),
    path('home/about',views.about_page,name='about'),
    path('home/contact',views.contact_page,name='contact'),
    path('home/privacy',views.privacy_page,name='privacy'),
    path('home/project_details',views.project_details_page,name='project_details'),
    path('home/project',views.projects_page,name='project'),
    path('home/qoute_page',views.qoute_page,name='qoute'),
    path('home/service_details',views.service_details_page,name='service_details'),
    path('home/service',views.service_page,name='service'),
    path('home/starter',views.starter_page,name='starter'),
    path('home/team_page',views.team_page,name='team'),
    path('home/terms',views.terms,name='terms'),
]
