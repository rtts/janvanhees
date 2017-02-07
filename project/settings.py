import os
PROJECT_DIR = os.path.dirname(__file__)

try:
    import uwsgi
    DEBUG = False
except ImportError:
    DEBUG = True

ADMINS = (('JJ', 'jj@rtts.eu'),)
SERVER_EMAIL = 'janvanhees@rtts.eu'

SECRET_KEY            = '-pz6gbp2(=c$fme)#!)3$rqw*x))&92n3aml+hmvfakog6s$l)'
ALLOWED_HOSTS         = ['localhost', 'janvanhees.created.today', 'www.atelierjanvanhees.nl']
STATIC_URL            = '/static/'
GRAPPELLI_ADMIN_TITLE = 'Jan van Hees Administration'
ROOT_URLCONF          = 'project.urls'
WSGI_APPLICATION      = 'project.wsgi.application'
STATIC_ROOT           = '/srv/janvanhees/static'
STATICFILES_DIRS      = (os.path.join(PROJECT_DIR, "static"),)
STATIC_URL            = "/static/"
MEDIA_ROOT            = '/srv/janvanhees/media'
MEDIA_URL             = "/media/"
CKEDITOR_UPLOAD_PATH  = "uploads/"
CKEDITOR_JQUERY_URL   = '//ajax.googleapis.com/ajax/libs/jquery/2.1.1/jquery.min.js'
LANGUAGE_CODE         = 'NL'
TIME_ZONE             = 'Europe/Amsterdam'
USE_I18N              = True
USE_L10N              = True
USE_TZ                = True

INSTALLED_APPS = (
    'ckeditor',
    'ckeditor_uploader',
    'embed_video',
#    'adminsortable',
#    'django_extensions',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'portfolio',
)

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(PROJECT_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

MIDDLEWARE_CLASSES = (
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.auth.middleware.SessionAuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
)

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'janvanhees',
        'USER': 'janvanhees',
    }
}

CKEDITOR_CONFIGS = {
    'default': {
        'autoGrow_onStartup': True,
        'forcePasteAsPlainText': True,
        'contentsCss': '/static/main.css', # sorry, should've computed this
        'toolbar_Full': [
            ['Format', 'Bold', 'Italic', 'Underline', 'RemoveFormat'],
            ['Anchor', 'Link', 'Image', 'Blockquote', 'Table', 'HorizontalRule'],
            ['NumberedList', 'BulletedList', '-', 'Outdent', 'Indent'],
            ['Find', 'Replace', 'Scayt'],
            ['Source'],
            ],
        'toolbar': 'Full',
        'height': 400,
        'width': '100%',
        'allowedContent': True, # this allows iframes, embeds, scripts, etc...
    }
}
