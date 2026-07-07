from django.contrib import admin
from django.urls import path
from . import views
#app url

urlpatterns = [
    path('register/',views.register, name='register'),
    path('savereg/',views.savereg, name='savereg'),
    path('login/',views.login, name='login'),
    path('loginchk/',views.loginchk, name='loginchk'),
    path('logout/',views.logout, name='logout'),
]