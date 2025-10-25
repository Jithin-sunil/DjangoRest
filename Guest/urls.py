from django.urls import path
from Guest import views

urlpatterns = [
    path('user/',views.user,name="user"),
    path('login/',views.login,name="login"),
]