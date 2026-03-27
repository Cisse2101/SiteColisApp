from django.db import models
from django.utils import timezone
from datetime import datetime

# Classe qui représente un colis dans la base de données
class Parcel(models.Model):

    # Liste des statuts possibles pour un colis
    STATUS_CHOICES = [
        (0, "Enregistré"),  # Le colis est créé
        (1, "Envoyé"),      # Le colis est en cours de livraison
        (2, "Livré"),       # Le colis est arrivé
    ]

    # Numéro unique du colis (généré automatiquement, non modifiable)
    num_colis = models.CharField(max_length=20, unique=True, editable=False)

    # Type du colis (ex : Standard, Express, Fragile)
    type_colis = models.CharField(max_length=100, default="")

    # Poids du colis (ex : 2.50 kg)
    poids = models.DecimalField(max_digits=10, decimal_places=2)

    # Adresse d’où part le colis
    adresse_depart = models.CharField(max_length=200)

    # Adresse de destination du colis
    adresse_destination = models.CharField(max_length=200)

    # Statut du colis (avec choix prédéfini)
    status = models.IntegerField(choices=STATUS_CHOICES, default=0)

    # Date et heure d’enregistrement du colis (automatique)
    date = models.DateTimeField(default=timezone.now)

    # Méthode appelée automatiquement quand on enregistre un colis
    def save(self, *args, **kwargs):

        # Si le numéro de colis n’existe pas encore
        if not self.num_colis:

            # On récupère la date actuelle
            now = datetime.now()

            # On extrait le mois (ex : 03)
            mois = now.strftime("%m")

            # On extrait l’année (ex : 26)
            annee = now.strftime("%y")

            # On compte combien de colis ont été créés ce mois-ci
            compteur = Parcel.objects.filter(
                date__year=now.year,
                date__month=now.month
            ).count() + 1

            # Création du numéro unique (ex : COL032601)
            self.num_colis = f"COL{mois}{annee}{compteur:02d}"

        # On appelle la sauvegarde normale de Django
        super().save(*args, **kwargs)

    # Méthode pour afficher le colis sous forme de texte
    def __str__(self):

        # On formate la date pour qu’elle soit lisible
        date_str = self.date.strftime("%d/%m/%Y %H:%M")

        # On retourne une phrase descriptive du colis
        return f"{self.num_colis} - {self.type_colis} - {self.poids} kg - {date_str} - {self.get_status_display()}"