from django.urls import path
from . import views
app_name="HomeApp"

urlpatterns=[
    path("",views.home_view,name="home"),
    path("cbv",views.HomeCBV.as_view(),name="cbv")
]