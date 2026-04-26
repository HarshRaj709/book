from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.UserCreateView.as_view(), name="user-create"),
    path("login/", views.LoginView.as_view(), name="user-login"),
]