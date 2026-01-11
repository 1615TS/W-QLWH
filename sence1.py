import platform
import subprocess
import sys
from error_popup import safe_show_error  # 导入通用错误弹窗

try:
    import tkinter as tk
    from tkinter import messagebox
except ImportError:
    tk = None
    messagebox = None

def check_windows_version():
    """
    检查系统是否为Windows且版本高于XP（排除XP及以下）
    返回值：
        True - 符合要求的Windows系统
        False - 非Windows或Windows XP及以下
    """
    os_name = platform.system()
    if os_name != 'Windows':
        return False
    
    try:
        win_release = float(platform.release())
        return win_release > 5.1
    except (ValueError, TypeError):
        return False

def show_error_message():
    """弹出系统版本不匹配的提示窗口（带复制功能）"""
    error_msg = "您的系统版本不匹配！仅支持Windows Vista及以上版本（不包括XP）。"
    safe_show_error(error_msg, __file__)

def run_start2_script():
    """运行start2.py脚本"""
    try:
        subprocess.run(
            [sys.executable, "start2.py"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
    except FileNotFoundError:
        safe_show_error("找不到start2.py文件，请确保该文件在当前目录下！", __file__)
    except subprocess.CalledProcessError as e:
        safe_show_error(f"运行start2.py时出错：{e.stderr}", __file__)
    except Exception as e:
        safe_show_error(f"运行脚本时发生未知错误：{str(e)}", __file__)

if __name__ == "__main__":
    # 主逻辑
    if check_windows_version():
        print("检测到符合要求的Windows系统，正在运行start2.py...")
        run_start2_script()
    else:
        show_error_message()