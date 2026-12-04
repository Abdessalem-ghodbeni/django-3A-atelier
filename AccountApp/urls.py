from django.urls import path

from AccountApp import views


urlpatterns = [
    path("medecins/", views.ListMedecin, name="list_medecin"),
]
