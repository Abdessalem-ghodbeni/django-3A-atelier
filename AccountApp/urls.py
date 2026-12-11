# from django.urls import path

# from AccountApp import views


# urlpatterns = [
#     path("medecins/", views.ListMedecin, name="list_medecin"),
# ]
from django.urls import path
from . import views

urlpatterns = [
    # Question 2 : URL dynamique pour afficher un message de bienvenue
    # <str:classe> signifie que Django récupère une chaîne de caractères depuis l'URL et la transmet à la fonction sous forme de paramètre nommé classe.
    path("bonjour/<str:classe>/", views.bonjour, name="bonjour"),
    # Question 3 : liste des médecins
    # path("medecins/", views.ListMedecin, name="liste_medecins"),
    path("medecins/", views.ListMedecin.as_view(), name="liste_medecins"),
    #     path(
    #     'medecins/',
    #     views.ListMedecin.as_view(),
    #     name='liste_medecins'
    # ),
    # Question 4 : détails d'un médecin
    path("medecins/<int:doctor_id>/", views.DetailMedecin, name="detail_medecin"),
    path("patients/", views.ListPatient.as_view(), name="liste_patients"),
]
