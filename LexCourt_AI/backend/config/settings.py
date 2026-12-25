from pathlib import Path
import os
from dotenv import load_dotenv
BASE_DIR=Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR/'.env')
SECRET_KEY=os.getenv('DJANGO_SECRET_KEY','local-development-only-change-me')
DEBUG=True
ALLOWED_HOSTS=['localhost','127.0.0.1']
ROOT_URLCONF='config.urls'
INSTALLED_APPS=['django.contrib.contenttypes','django.contrib.auth','rest_framework','corsheaders','cases']
MIDDLEWARE=['corsheaders.middleware.CorsMiddleware','django.middleware.common.CommonMiddleware']
CORS_ALLOWED_ORIGINS=['http://localhost:5173','http://127.0.0.1:5173']
DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'
USE_TZ=True
REST_FRAMEWORK={'DEFAULT_AUTHENTICATION_CLASSES':[],'DEFAULT_PERMISSION_CLASSES':['rest_framework.permissions.AllowAny']}
