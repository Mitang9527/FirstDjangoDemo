import os
import sys
from pathlib import Path

def get_script_root() -> Path:
    """
    获取当前脚本所在的根目录。
    通过向上查找，直到找到脚本所在目录的上级目录。
    :return: 项目根目录的路径
    """
    script_path = Path(__file__).resolve()
    return script_path.parent

def get_project() -> Path:
    """
    :return: 当前脚本路径
    """
    current_path = Path(os.getcwd())
    return current_path

def get_project_root() -> Path:
    """
    获取项目的最根目录，假设根目录下有特定的标识文件，如 '.git' 目录或 'README.md' 等。
    :return: 项目根目录的路径
    """
    current_path = Path(__file__).resolve()

    while current_path != current_path.parent:
        if (current_path / '.git').exists() or (current_path / 'README.md').exists():
            return current_path
        current_path = current_path.parent

    return current_path

def get_absolute_path(path):
    """
        返回文件的绝对路径
        如果路径包含起点（例如Unix '/'），则使用指定的起点
        而不是当前工作目录。文件路径的起点是
        允许以波浪号“~”开头，它将被用户的主目录替换。
    """
    fp, fn = os.path.split(path)
    if not fp:
        fp = os.getcwd()
    fp = os.path.abspath(os.path.expanduser(fp))
    return os.path.join(fp, fn)




