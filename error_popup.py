# error_popup.py
import tkinter as tk
from tkinter import ttk, messagebox
import sys
import webbrowser  # 用于打开QQ加群链接

def show_error_window(error_msg, error_file):
    """
    显示带复制功能+联系作者的错误弹窗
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
    full_error = f"错误文件：{error_file}\n错误原因：{error_msg}"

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
    txt_msg.config(state="disabled")  # 只读

    # 3. 复制按钮功能
    def copy_error_info():
        try:
            root.clipboard_clear()  # 清空剪贴板
            root.clipboard_append(full_error)  # 写入完整错误信息
            messagebox.showinfo("成功", "错误信息已复制到剪贴板！")
        except Exception as e:
            messagebox.showerror("失败", f"复制失败：{str(e)}")

    # 联系作者（打开QQ加群链接）- 已更新群号为1080143047
    def open_qq_group():
        try:
            # 适配1080143047的QQ加群通用链接（可通过QQ群分享功能重新生成）
            qq_group_url = f"https://jq.qq.com/?_wv=1027&k=你的专属密钥"  # 注：替换为实际生成的链接
            # 备用：直接唤起QQ客户端的协议（群号1080143047）
            qq_client_url = f"tencent://groupwpa/?subcmd=all&param=7&groupid=1080143047"
            webbrowser.open(qq_client_url)  # 优先唤起客户端，体验更好
            messagebox.showinfo("提示", "正在打开QQ加群链接，请在浏览器/QQ中完成加入～")
        except Exception as e:
            # 手动提示的群号已更新为1080143047
            messagebox.showerror("失败", f"打开加群链接失败：{str(e)}\n可手动添加群号：1080143047")

    # 按钮布局
    btn_contact = ttk.Button(root, text="联系作者", command=open_qq_group)
    btn_contact.place(x=30, y=220, width=140, height=40)
    
    btn_copy = ttk.Button(root, text="复制错误信息", command=copy_error_info)
    btn_copy.place(x=180, y=220, width=140, height=40)

    btn_close = ttk.Button(root, text="关闭", command=root.destroy)
    btn_close.place(x=330, y=220, width=100, height=40)

    root.mainloop()

# 兼容无tkinter的情况
def safe_show_error(error_msg, error_file):
    """兼容封装：有tkinter则弹窗口，无则命令行输出"""
    try:
        show_error_window(error_msg, error_file)
    except ImportError:
        # 命令行输出的群号已更新为1080143047
        print(f"\033[91m===== 错误信息 =====\033[0m")
        print(f"错误文件：{error_file}")
        print(f"错误原因：{error_msg}")
        print(f"\033[93m联系作者：QQ群 1080143047\033[0m")
        print(f"\033[91m====================\033[0m")

if __name__ == "__main__":
    # 测试弹窗
    safe_show_error("文件不存在，无法重命名", "main.py")