"""Django settings for blog_project.

Beginner-friendly comments are included to help teaching:
- This file configures installed apps, middleware, DB, REST framework and CORS.
- For learning: settings kept simple (SQLite) so students can run locally.
"""

from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'replace-this-in-production'

DEBUG = True

ALLOWED_HOSTS = ['*']

# Installed apps: Django + DRF + auth token + CORS + our 'blog' app
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',                     # Django REST Framework
    'rest_framework.authtoken',           # Token auth for simple auth endpoints
    'corsheaders',                        # To allow requests from frontend dev server
    'blog',                               # Our blog app
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',   # should come before CommonMiddleware
    'django.middleware.common.CommonMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]

ROOT_URLCONF = 'blog_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {'context_processors': [
            'django.template.context_processors.debug',
            'django.template.context_processors.request',
            'django.contrib.auth.context_processors.auth',
            'django.contrib.messages.context_processors.messages',
        ]},
    },
]

WSGI_APPLICATION = 'blog_project.wsgi.application'

# Simple SQLite DB so students don't need to configure Postgres.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation kept default
AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'

# Allow frontend dev server (React) to access the API.
CORS_ALLOWED_ORIGINS = ["http://localhost:5173",
    "http://127.0.0.1:5173",]
    

# REST Framework settings: use token auth and simple permissions
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
}
