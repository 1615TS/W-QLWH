# create_error_popup.py
# 一键生成error_popup.py文件的脚本
import os

# error_popup.py的完整代码内容
error_popup_code = '''# error_popup.py
import tkinter as tk
from tkinter import ttk, messagebox
import sys

def show_error_window(error_msg, error_file):
    """
    显示带复制功能的错误弹窗
    :param error_msg: 错误原因（字符串）
    :param error_file: 出错的文件路径/名称（字符串）
    """
    # 主弹窗窗口
    root = tk.Tk()
    root.title("错误提示")
    root.geometry("500x300")
    root.resizable(False, False)
    root.attributes("-topmost", True)  # 置顶显示

    # 组装完整错误信息
    full_error = f"错误文件：{error_file}\\n错误原因：{error_msg}"

    # 1. 错误文件标签
    lbl_file = ttk.Label(root, text="错误文件：", font=("微软雅黑", 10, "bold"))
    lbl_file.place(x=20, y=20, width=80, height=30)
    txt_file = ttk.Entry(root, font=("微软雅黑", 10))
    txt_file.place(x=100, y=20, width=380, height=30)
    txt_file.insert(0, error_file)
    txt_file.config(state="readonly")  # 只读

    # 2. 错误原因标签 + 文本框（换行显示）
    lbl_msg = ttk.Label(root, text="错误原因：", font=("微软雅黑", 10, "bold"))
    lbl_msg.place(x=20, y=60, width=80, height=30)
    txt_msg = tk.Text(root, font=("微软雅黑", 10), wrap=tk.WORD)
    txt_msg.place(x=100, y=60, width=380, height=150)
    txt_msg.insert(tk.END, error_msg)
    txt_msg.config(state="readonly")  # 只读

    # 3. 复制按钮功能
    def copy_error_info():
        try:
            root.clipboard_clear()  # 清空剪贴板
            root.clipboard_append(full_error)  # 写入完整错误信息
            messagebox.showinfo("成功", "错误信息已复制到剪贴板！")
        except Exception as e:
            messagebox.showerror("失败", f"复制失败：{str(e)}")

    # 复制按钮
    btn_copy = ttk.Button(root, text="复制错误信息", command=copy_error_info)
    btn_copy.place(x=180, y=220, width=140, height=40)

    # 关闭按钮
    btn_close = ttk.Button(root, text="关闭", command=root.destroy)
    btn_close.place(x=330, y=220, width=100, height=40)

    root.mainloop()

# 兼容无tkinter的情况（Linux/macOS）
def safe_show_error(error_msg, error_file):
    """兼容封装：有tkinter则弹窗口，无则命令行输出"""
    try:
        show_error_window(error_msg, error_file)
    except ImportError:
        # 无tkinter时命令行高亮输出
        print(f"\\033[91m===== 错误信息 =====\\033[0m")
        print(f"错误文件：{error_file}")
        print(f"错误原因：{error_msg}")
        print(f"\\033[91m====================\\033[0m")

if __name__ == "__main__":
    # 测试弹窗
    safe_show_error("文件不存在，无法重命名", "main.py")
'''

# 写入文件
try:
    with open("error_popup.py", "w", encoding="utf-8") as f:
        f.write(error_popup_code)
    print("✅ error_popup.py 文件已成功创建！")
    print("💡 现在你可以正常运行sence1.py/main.py等脚本了")
except Exception as e:
    print(f"❌ 创建文件失败：{str(e)}")
    print("🔍 请检查当前目录是否有写入权限")