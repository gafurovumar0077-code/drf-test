from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path('register/', registrsation, name='registration'),
    path('login/', login_api_viw, name='login_user'),
    path('logout/', logout_user, name='logout')
]