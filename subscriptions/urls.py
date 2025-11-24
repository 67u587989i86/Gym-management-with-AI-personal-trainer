from django.urls import path
from . import views

urlpatterns = [
    path("", views.plan_list, name="plan_list"),  # keep name as plan_list
    path("buy/", views.buy_subscription, name="buy_subscription"),
]
