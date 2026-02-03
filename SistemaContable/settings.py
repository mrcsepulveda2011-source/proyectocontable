"""
Django settings for SistemaContable project.
AUDITORÍA: 10 Bloques verificados. Prioridad de App Contable activada.
"""
import os
from pathlib import Path

# B1: DIRECTORIOS BASE
BASE_DIR = Path(__file__).resolve().parent.parent

# B2: SEGURIDAD
SECRET_KEY = 'django-insecure-eb5a-ypqq)e54=t+6)vew8qnnsdnwuxgzwkqzcju-pq6*-*pvf'
DEBUG = True

# B3: ACCESO (IP 192.168.12.145 verificada)
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', '192.168.12.145']

# B4 y B5: APLICACIONES Y FORMATO (Prioridad corregida para evitar 404)
INSTALLED_APPS = [
    'app_contable',               # Primero para prioridad de los 16 módulos
    'django.contrib.humanize',    # Para puntos de mil
    'mathfilters',                # Para cálculos en plantillas
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

# B6: MIDDLEWARE
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'SistemaContable.urls'

# B7: TEMPLATES  ✅ ARREGLADO
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        "DIRS": [BASE_DIR / "app_contable" / "templates"],

        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'SistemaContable.wsgi.application'

# B8: BASE DE DATOS
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'Contabilidad_Felipe',
        'USER': 'cont_user',
        'PASSWORD': '1234',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}

# B9: INTERNACIONALIZACIÓN (Chile)
LANGUAGE_CODE = 'es-cl'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_L10N = False
USE_TZ = True

USE_THOUSAND_SEPARATOR = True
THOUSAND_SEPARATOR = '.'
DECIMAL_SEPARATOR = ','

# B10: ESTÁTICOS
STATIC_URL = 'static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
