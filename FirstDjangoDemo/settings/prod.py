from .base import *

DEBUG = False
ALLOWED_HOSTS = ['']  # 服务器域名地址

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': '',
        'USER': '',
        'PASSWORD': '',
        'HOST': '',
        'PORT': '',
    }
}

# 配置静态文件路径
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
