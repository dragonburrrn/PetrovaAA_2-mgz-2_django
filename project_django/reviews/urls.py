from django.urls import path
from .views import *

urlpatterns = [
    path('', reviews_page, name='reviews'),
    path('thanks/', thanks_page, name='thanks'),
]