from django.http import HttpResponse
from django.shortcuts import render
from .form import RegisterParcelForm
from .models import Parcel

def aceuil(request):
    nb_colis = len(Parcel.objects.all())
    nom_entrepot = "City Express"

    context = {
        'nb_colis': nb_colis,
        'nom_entrepot': nom_entrepot
    }

    return render(request, 'index.html', context=context)


def tracking_page(request):
    parcel = None
    error = None

    if request.method == 'POST':
        tracking_number = request.POST.get('tracking_number')

        if tracking_number:
            parcel = Parcel.objects.filter(num_colis=tracking_number).first()

            if not parcel:
                error = "Colis non trouvé ❌"
        else:
            error = "Veuillez entrer un numéro de suivi"

    return render(request, 'tracking.html', {
        'parcel': parcel,
        'error': error
    })


def parcels_page(request):
    return render(request, 'parcels.html', {
        'colis': Parcel.objects.all()
    })


def add_parcels_page(request):
    if request.method == 'POST':
        form = RegisterParcelForm(request.POST)

        if form.is_valid():
            form.save()
            return HttpResponse("Colis enregistré avec succès !")
    else:
        form = RegisterParcelForm()

    return render(request, 'add_parcels.html', {'form': form})