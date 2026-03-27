from django.contrib import admin
from django.urls import path
from app.views import aceuil, tracking_page, parcels_page, add_parcels_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', aceuil),
    path('tracking/', tracking_page),
    path('parcels/', parcels_page),
    path('add/', add_parcels_page),
]