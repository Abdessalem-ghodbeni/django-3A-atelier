from django.shortcuts import render
from .models import Doctor


def ListMedecin(request):

    # 1. Récupérer tous les médecins
    # 2. Trier les médecins selon leur username
    medecins = Doctor.objects.all().order_by("username")

    # 3. Préparer les données à transmettre au template
    context = {"medecins": medecins}

    # 4. Envoyer les données au fichier HTML
    return render(request, "AccountApp/list_medecin.html", context)
