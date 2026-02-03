from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # 1. CAMBIA ESTO: Mueve el admin a una ruta que no choque
    path('panel-interno/', admin.site.urls), 

    # 2. TU APP DEBE SER LA RAÍZ
    path('', include('app_contable.urls')),
]