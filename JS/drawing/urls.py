from django.urls import path
from . import views

urlpatterns = [
    path("", views.drawing, name="drawing"),
]