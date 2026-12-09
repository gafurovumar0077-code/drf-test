from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path("create_post/", post_create, name='post_create'),
    path('updated_post/', post_update, name='post_update'),
]