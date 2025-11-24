from django.urls import path
from . import views

urlpatterns = [
    path("", views.supplement_list, name="supplement_list"),
]
