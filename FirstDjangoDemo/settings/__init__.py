import os
from typing import Text
import environ


def root_path():
    """ 获取 根路径 """
    path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    return path


def ensure_path_sep(path: Text) -> Text:
    """兼容 windows 和 linux 不同环境的操作系统路径 """
    if "/" in path:
        path = os.sep.join(path.split("/"))

    if "\\" in path:
        path = os.sep.join(path.split("\\"))

    return root_path() + path


env = environ.Env()
environ.Env.read_env()
settings_module = env('DJANGO_SETTINGS_MODULE', default='FirstDjangoDemo.settings.dev')
try:
    settings = __import__(settings_module, globals(), locals(), [], 0)
except ImportError as e:
    raise ImportError(f"Cannot import settings module: {settings_module}. {str(e)}")

LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'