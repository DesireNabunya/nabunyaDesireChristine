from django.urls import path

from polls import views

urlpatterns = [
    path("", views.home_view, name="home"),
    path("home/", views.home_view, name="home"),
]