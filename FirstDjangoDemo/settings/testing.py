from .base import *

DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',  # 使用 SQLite 数据库
    }
}

# 开发时使用静态文件
STATICFILES_DIRS = [
    BASE_DIR / "static",
]
