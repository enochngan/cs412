# File: urls.py
# Author: Enoch Ngan (engan@bu.edu), 01/29/2026
# Description: Defines the URL routing for the quotes Django application,
# mapping to their corresponding view functions.

from django.urls import path
from django.conf import settings
from . import views

# URL patterns for the quotes app
urlpatterns = [
    path(r'', views.quote, name="quote_home"),
    path(r'about/', views.about, name="quote_about"),
    path(r'show_all/', views.show_all, name="quote_show_all"),
    path(r'quote/', views.quote, name="quote_quote"),
]
