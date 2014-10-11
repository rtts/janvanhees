from django.conf.global_settings import TEMPLATE_CONTEXT_PROCESSORS

import os
# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

try:
    from project.local_settings import DEBUG
except ImportError as e:
    DEBUG = False

SECRET_KEY            = '-pz6gbp2(=c$fme)#!)3$rqw*x))&92n3aml+hmvfakog6s$l)'
TEMPLATE_DEBUG        = DEBUG
ALLOWED_HOSTS         = ['localhost', 'janvanhees.created.today', 'www.atelierjanvanhees.nl']
STATIC_URL            = '/static/'
GRAPPELLI_ADMIN_TITLE = 'Jan van Hees Administration'
ROOT_URLCONF          = 'project.urls'
WSGI_APPLICATION      = 'project.wsgi.application'
STATIC_ROOT           = os.path.join(BASE_DIR, "static")
STATICFILES_DIRS      = (os.path.join(BASE_DIR, "files"),)
STATIC_URL            = "/static/"
MEDIA_ROOT            = '/srv/janvanhees'
MEDIA_URL             = "/media/"
CKEDITOR_UPLOAD_PATH  = "uploads/"
CKEDITOR_JQUERY_URL   = '//ajax.googleapis.com/ajax/libs/jquery/2.1.1/jquery.min.js'
TEMPLATE_DIRS         = [os.path.join(BASE_DIR, 'templates')]

INSTALLED_APPS = (
    'ckeditor',
    'adminsortable',
    'django_extensions',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'portfolio',
)

MIDDLEWARE_CLASSES = (
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.auth.middleware.SessionAuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
)

TEMPLATE_CONTEXT_PROCESSORS += (
    'django.core.context_processors.request',
)

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'janvanhees',
        'USER': 'janvanhees',
    }
}

LANGUAGE_CODE = 'en-us'
TIME_ZONE     = 'UTC'
USE_I18N      = True
USE_L10N      = True
USE_TZ        = True

CKEDITOR_CONFIGS = {
    'default': {
        'autoGrow_onStartup': True,
        'forcePasteAsPlainText': True,
        'contentsCss': '/static/main.css', # sorry, should've computed this                                                                        
        'toolbar_Full': [
            ['Format', 'Bold', 'Italic', 'Underline', 'RemoveFormat'],
            ['Link', 'Image', 'Blockquote', 'Table', 'HorizontalRule'],
            ['NumberedList', 'BulletedList', '-', 'Outdent', 'Indent'],
            ['Find', 'Replace', 'Scayt'],
            ['Source'],
            ],
        'toolbar': 'Full',
        'height': 400,
        'width': '100%'
        }
    }
