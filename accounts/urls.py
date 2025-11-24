from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # path("login/", auth_views.LoginView.as_view(template_name="accounts/login.html"), name="login"),
    # path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("login/", views.member_login, name="member_login"),
    path("logout/", views.member_logout, name="member_logout"),
    path("dashboard/", views.member_dashboard, name="member_dashboard"),
    path("signup/", views.signup, name="member_signup"),
    
]
