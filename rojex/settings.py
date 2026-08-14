from pathlib import Path
from decouple import config
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = config('SECRET_KEY', default='django-insecure-dev-key-please-change-in-production')
DEBUG = config('DJANGO_DEBUG', default='True') == 'True'
ALLOWED_HOSTS = config(
    'ALLOWED_HOSTS',
    default='localhost,127.0.0.1,.vercel.app,rojexlabs.site,www.rojexlabs.site'
).split(',')

CSRF_TRUSTED_ORIGINS = config(
    'CSRF_TRUSTED_ORIGINS',
    default='https://rojexlabs.site,https://www.rojexlabs.site,https://*.vercel.app'
).split(',')

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'whitenoise.runserver_nostatic',
    'django.contrib.staticfiles',
    'storages',
    'core',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'rojex.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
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

WSGI_APPLICATION = 'rojex.wsgi.application'

# ── Database ───────────────────────────────────────────────────
_db_url     = config('DATABASE_URL', default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}")
_is_pg      = _db_url.startswith(('postgres://', 'postgresql://'))

DATABASES = {
    'default': dj_database_url.config(
        default=_db_url,
        conn_max_age=0,          # fresh connection per request — safe for Vercel serverless
        ssl_require=_is_pg,      # enforce SSL for Supabase; skip for local SQLite
    )
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Lagos'
USE_I18N = True
USE_TZ = True

# ── Static files (WhiteNoise) ─────────────────────────────────
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# ── Supabase client credentials ───────────────────────────────
SUPABASE_URL = config('SUPABASE_URL', default='')
SUPABASE_KEY = config('SUPABASE_KEY', default='')

# ── Supabase Storage — S3-compatible ─────────────────────────
_SUPABASE_PROJECT = 'qeqmdsiatmtesxacwxcn'

AWS_ACCESS_KEY_ID       = config('SUPABASE_S3_ACCESS_KEY_ID',     default='')
AWS_SECRET_ACCESS_KEY   = config('SUPABASE_S3_SECRET_ACCESS_KEY', default='')
AWS_STORAGE_BUCKET_NAME = config('SUPABASE_S3_BUCKET',            default='rojex-media')
AWS_S3_REGION_NAME      = 'us-east-1'   # Supabase uses this for S3 compatibility
AWS_S3_ENDPOINT_URL     = f'https://{_SUPABASE_PROJECT}.supabase.co/storage/v1/s3'
AWS_S3_ADDRESSING_STYLE = 'path'        # required for Supabase
AWS_DEFAULT_ACL         = 'public-read'
AWS_QUERYSTRING_AUTH    = False         # public URLs — no signed params

# Media files served from Supabase Storage when credentials are set;
# falls back to local /media/ otherwise (useful for local dev without a bucket).
if AWS_ACCESS_KEY_ID:
    DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
    MEDIA_URL = (
        f'https://{_SUPABASE_PROJECT}.supabase.co'
        f'/storage/v1/object/public/{AWS_STORAGE_BUCKET_NAME}/'
    )
else:
    MEDIA_ROOT = BASE_DIR / 'media'
    MEDIA_URL  = '/media/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {'console': {'class': 'logging.StreamHandler'}},
    'root': {'handlers': ['console'], 'level': 'WARNING'},
    'loggers': {
        'core': {'handlers': ['console'], 'level': 'DEBUG', 'propagate': False},
    },
}

# ── Telegram Bot ──────────────────────────────────────────────
TG_TOKEN    = config('TG_TOKEN',    default='')
TG_CHAT_ID  = config('TG_CHAT_ID',  default='')
TG_TOPIC_ID = config('TG_TOPIC_ID', default='')
