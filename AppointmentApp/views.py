from django.shortcuts import render, get_object_or_404

# Create your views here.
from django.http import Http404

from .models import Appointment, Status


def ListeRdvParStatut(request, status):
    """
    Affiche les rendez-vous selon le statut fourni dans l'URL.
    """

    # Faire correspondre les valeurs textuelles de l'URL
    # aux valeurs réellement enregistrées dans la base de données.
    correspondance_statuts = {
        "en-attente": Status.PENDING,
        "confirme": Status.CONFIRMED,
        "annule": Status.CANCELLED,
    }

    # Vérifier que le statut reçu est autorisé.
    if status not in correspondance_statuts:
        raise Http404("Statut de rendez-vous inconnu.")

    # Récupérer la valeur réelle du statut.
    statut_db = correspondance_statuts[status]

    # Récupérer les rendez-vous correspondant à ce statut.
    # select_related permet de charger le médecin et le patient
    # associés à chaque rendez-vous.
    rdvs = (
        Appointment.objects.filter(status=statut_db)
        .select_related("doctor", "patient")
        .order_by("appointment_date")
    )

    # Récupérer le libellé lisible du statut.
    statut_label = Status(statut_db).label

    context = {"rdvs": rdvs, "statut": statut_label}

    return render(request, "AppointmentApp/list_rdv_status.html", context)


def DetailRdv(request, patient_id, rdv_id):
    """
    Affiche les informations détaillées d'un rendez-vous
    appartenant au patient indiqué dans l'URL.
    """

    # Rechercher le rendez-vous en vérifiant simultanément :
    # - son identifiant ;
    # - l'identifiant du patient auquel il appartient.
    #
    # Cela évite d'afficher le rendez-vous d'un autre patient.
    rdv = get_object_or_404(
        Appointment.objects.select_related("doctor", "patient"),
        id=rdv_id,
        patient_id=patient_id,
    )

    context = {"rdv": rdv}

    return render(request, "AppointmentApp/detail_rdv_patient.html", context)
