from django import forms
from .models import Parcel

class RegisterParcelForm(forms.ModelForm):
    # num_colis retiré car généré automatiquement
    class Meta:
        model = Parcel
        fields = ['type_colis', 'poids', 'adresse_depart', 'adresse_destination', 'date', 'heure', 'status']

    adresse_destination = forms.CharField(max_length=200, label="Adresse de destination")

    date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label="Date d'enregistrement"
    )

    heure = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'}),
        label="Heure d'enregistrement"
    )

    STATUS_CHOICES = [
        (0, "Enregistré"),
        (1, "Envoyé"),
        (2, "Livré"),
    ]

    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        label="Statut du colis"
    )