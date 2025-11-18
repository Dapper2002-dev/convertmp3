from django.urls import path
from . import views

urlpatterns = [
    path("", views.convert_multiple_m4a_to_mp3, name="converter"),
]