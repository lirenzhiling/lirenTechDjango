from django.conf.urls import include, url
from django.contrib import admin
from .views import *

urlpatterns=[
    url(r'^index/', index),
    url(r'^check_username/', check_username),
    url(r'^payment/', Payment.as_view()),
    url(r'^payment_status/', Payment_status.as_view()),
    url(r'^send_code/', send_code),
    url(r'^register/', register),
    url(r'^login/', login),
    url(r'^logout/', logout),
    url(r'^$^', index),
]