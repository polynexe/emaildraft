from django.contrib import admin
from django.urls import path

from Email.views import email_view

app_name = 'Email'  # This is the line you need to add, added this line to define the app namespace


urlpatterns = [
    path('compose/', email_view, name="email_view"), # Updated to use the correct view function name, from name="email" to name="email_view"

]