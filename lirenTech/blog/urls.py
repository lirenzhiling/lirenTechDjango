from django.conf.urls import include, url
from django.contrib import admin
from .views import *

urlpatterns = [
    url(r'^detail/', detail),
    url(r'^write/', write),
    url(r'^interest/', interest),
    url(r'^car/', car),
    url(r'^available/', available),
    url(r'^deliver/', deliver),
]