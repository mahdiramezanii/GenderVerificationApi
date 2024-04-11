from django.urls import path
from . import views
app_name="HomeApp"

urlpatterns=[
    path("",views.home_view,name="home"),
    path("cbv",views.HomeCBV.as_view(),name="cbv"),
    path("gender_verification/",views.GenderVerificationView.as_view(),name="gender_verification")
]