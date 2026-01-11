import psutil
import time
import tkinter as tk
from tkinter import messagebox

def check_process_status(process_name):
    """
    静默检测指定进程是否运行
    :param process_name: 进程名（如 SenrenBanka.exe）
    :return: 运行返回True，否则返回False
    """
    try:
        for proc in psutil.process_iter(['name']):
            try:
                if proc.info['name'].lower() == process_name.lower():
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
    except Exception:
        pass
    return False

def show_annoying_window():
    """
    显示自定义弹窗（最大化），点击关闭按钮会重新打开窗口
    标题：伪·千恋万花 | 内容：你上当了 | 图标：错误
    """
    # 创建主窗口
    root = tk.Tk()
    # 设置窗口标题
    root.title("伪·千恋万花")
    
    # ========== 新增：窗口最大化 ==========
    # state('zoomed') 是Windows下标准的最大化（保留窗口边框），比全屏更符合需求
    root.state('zoomed')
    # 禁止调整窗口大小（最大化后依然生效）
    root.resizable(False, False)
    
    # 重写关闭事件：点击X时不关闭，而是重新打开窗口
    def on_close():
        root.destroy()
        show_annoying_window()
    
    root.protocol("WM_DELETE_WINDOW", on_close)
    
    # 错误图标（内置位图）+ 提示文字
    # 为最大化窗口适配布局：让内容居中且放大字体
    frame = tk.Frame(root)
    frame.pack(expand=True, fill='both')  # 自适应最大化窗口
    
    icon_label = tk.Label(frame, bitmap="error", font=("", 20))  # 放大图标显示
    icon_label.pack(side=tk.LEFT, padx=50, pady=50)
    
    text_label = tk.Label(frame, text="你上当了", font=("微软雅黑", 48, "bold"))  # 放大文字
    text_label.pack(side=tk.RIGHT, padx=50, pady=50)
    
    # 保持窗口循环
    root.mainloop()

if __name__ == "__main__":
    target_exe = "SenrenBanka.exe"
    
    # 检测进程启动
    print(f"等待进程 {target_exe} 启动...")
    while True:
        if check_process_status(target_exe):
            print(f"进程 {target_exe} 已启动")
            break
        time.sleep(1)
    
    # 检测进程关闭
    print(f"监控进程 {target_exe} 运行状态，等待关闭...")
    while True:
        if not check_process_status(target_exe):
            print(f"进程 {target_exe} 已关闭")
            break
        time.sleep(1)
    
    # 弹出最大化窗口
    show_annoying_window()