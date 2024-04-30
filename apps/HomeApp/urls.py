from django.urls import path
from . import views
app_name="HomeApp"

urlpatterns=[

    path("gender_verification/",views.GenderVerificationView.as_view(),name="gender_verification"),
]