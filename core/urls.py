from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("donors/", views.donor_list, name="donors"),
    path("donors/register/", views.donor_register, name="donor_register"),
    path("request/", views.request_create, name="request_blood"),
    path("my-requests/", views.my_requests, name="my_requests"),
]
