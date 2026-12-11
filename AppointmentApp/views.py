from django.shortcuts import render, get_object_or_404

# Create your views here.
from django.http import Http404

from .models import Appointment, Status


from AccountApp.models import Patient
from django.views.generic import UpdateView
from django.urls import reverse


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


def MesRdv(request, patient_id):
    """
    Affiche tous les rendez-vous du patient sélectionné.
    """

    # Récupérer le patient correspondant à l'identifiant reçu.
    # Si le patient n'existe pas, retourner une erreur 404.
    patient = get_object_or_404(Patient, id=patient_id)

    # Récupérer les rendez-vous de ce patient.
    # select_related permet de récupérer également le médecin associé.
    # order_by trie les rendez-vous chronologiquement.
    rdvs = (
        Appointment.objects.filter(patient=patient)
        .select_related("doctor")
        .order_by("appointment_date")
    )

    context = {"patient": patient, "rdvs": rdvs}

    return render(request, "AppointmentApp/mes_rdv.html", context)


from django.views.generic import UpdateView
from django.urls import reverse
from django.shortcuts import get_object_or_404

from AccountApp.models import Patient
from .models import Appointment, Status


class UpdateRdv(UpdateView):
    """
    Permet de modifier un rendez-vous avec UpdateView.
    """

    model = Appointment

    # Template contenant le formulaire de modification
    template_name = "AppointmentApp/update_rdv.html"

    # Nom de la variable représentant le rendez-vous dans le template
    context_object_name = "rdv"

    # Identifiant du rendez-vous transmis dans l'URL
    pk_url_kwarg = "rdv_id"

    # Seuls ces deux champs peuvent être modifiés par le patient.
    # Le statut n'est volontairement pas inclus.
    fields = ["appointment_date", "reason"]

    def get_queryset(self):
        """
        Limiter la modification aux rendez-vous du patient indiqué
        dans l'URL et dont le statut est PENDING.
        """

        # Vérifier d'abord que le patient existe.
        patient = get_object_or_404(Patient, id=self.kwargs["patient_id"])

        # Retourner uniquement les rendez-vous en attente
        # appartenant au patient concerné.
        return Appointment.objects.filter(patient=patient, status=Status.PENDING)

    def get_success_url(self):
        """
        Après la modification, retourner à la liste
        des rendez-vous du patient.
        """

        return reverse("mes_rdv", kwargs={"patient_id": self.kwargs["patient_id"]})
