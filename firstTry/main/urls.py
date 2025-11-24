from django.contrib import admin
from django.urls import path, include
from .views import test_view, about, index, style

urlpatterns = [
    path('iBeck/', test_view),
    path('about/', about),
    path('page/', index),
    path('style/', index)
]