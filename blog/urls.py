from django.urls import path

from  .views import *

urlpatterns = [
    path('',main,name='main'),
    path('home/',home,name='home'),
    path('new/',new, name='new'),
    path('contact/',contact,name='contact'),
    path('about/',about,name='about')
]