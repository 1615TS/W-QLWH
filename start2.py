import tkinter as tk
from tkinter import messagebox
from error_popup import safe_show_error  # 导入通用错误弹窗

# 标记是否同意条约（核心：只有同意时才执行脚本）
is_agree = False

# 定义窗口关闭后要执行的函数（仅同意时执行）
def run_opengalgame_script():
    if is_agree:
        try:
            print("窗口已关闭，开始执行 galgame 脚本...")
            messagebox.showinfo("执行中", "正在启动Galgame脚本，请稍候...")
            # 这里替换为实际要运行的代码（比如导入opengalgame.py并调用）
            import opengalgame
            opengalgame.run_exe()
        except Exception as e:
            safe_show_error(f"启动Galgame失败：{str(e)}", __file__)
    else:
        print("用户不同意条约，未执行脚本")

def on_agree():
    global is_agree
    is_agree = True
    messagebox.showinfo("提示", "你已同意相关条约，即将启动程序！")
    root.destroy()  # 销毁窗口

def on_disagree():
    if messagebox.askyesno("确认", "你确定不同意相关条约吗？程序将退出！"):
        messagebox.showinfo("提示", "感谢你的理解，程序已退出。")
        root.destroy()  # 确认不同意后销毁窗口

def on_close():
    safe_show_error("请先选择“同意”或“不同意”后再关闭窗口！", __file__)

# 创建主窗口
root = tk.Tk()
root.title("用户使用协议确认")
root.iconbitmap(default="")  # 可选：添加窗口图标，替换为空字符串为你的图标路径

# 窗口尺寸与居中（优化尺寸，适配不同屏幕）
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = 700  # 加宽，提升阅读体验
window_height = 650  # 加高，避免内容挤压
x = int((screen_width - window_width) / 2)
y = int((screen_height - window_height) / 2)
root.geometry(f"{window_width}x{window_height}+{x}+{y}")

# 窗口配置（增强体验）
root.attributes('-topmost', True)  # 窗口置顶
root.protocol("WM_DELETE_WINDOW", on_close)  # 拦截关闭按钮
root.resizable(False, False)  # 禁止调整窗口大小
root.configure(bg="#f5f5f5")  # 设置窗口背景色，更舒适

# 条约文本区域（带滚动条，优化样式）
scrollbar = tk.Scrollbar(root, bg="#e0e0e0", troughcolor="#f0f0f0")
scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)

treaty_text = tk.Text(
    root,
    wrap=tk.WORD,
    yscrollcommand=scrollbar.set,
    font=("微软雅黑", 12),  # 更通用的字体，适配不同系统
    bg="white",
    fg="#333333",
    relief=tk.FLAT,  # 去掉边框，更简洁
    padx=15,
    pady=15
)
# 填充条约内容（可自行扩展）
treaty_content = """
用户使用协议
=============================
1. 本程序仅用于个人学习、研究和交流目的，严禁用于任何商业盈利活动。
2. 使用本程序即表示你同意遵守《中华人民共和国网络安全法》《计算机软件保护条例》等相关法律法规。
3. 开发者不对因使用本程序造成的任何直接或间接损失承担法律责任，包括但不限于数据丢失、设备损坏等。
4. 你可以自由修改和分发本程序的源代码，但需保留原作者的版权声明，且不得修改协议的核心条款。
5. 本协议的最终解释权归开发者所有，如有争议可通过友好协商解决。
6. 如你不同意本协议的任何条款，请勿使用本程序，点击“不同意”将直接退出。
=============================
请仔细阅读以上用户使用协议，确认无误后选择是否同意！
"""
treaty_text.insert(tk.END, treaty_content)
treaty_text.config(state=tk.DISABLED)  # 禁止编辑，但保留复制功能
treaty_text.pack(side=tk.TOP, fill=tk.BOTH, padx=15, pady=(15, 10), expand=True)

# 绑定滚动条
scrollbar.config(command=treaty_text.yview)

# 按钮容器（优化布局，居中显示）
button_frame = tk.Frame(root, bg="#f5f5f5")
button_frame.pack(side=tk.BOTTOM, pady=20)

# 同意按钮（优化样式，增加hover效果）
agree_btn = tk.Button(
    button_frame,
    text="同意",
    width=15,
    height=2,
    bg="#4CAF50",
    fg="white",
    font=("微软雅黑", 12, "bold"),
    relief=tk.FLAT,
    command=on_agree
)
# 按钮hover效果
def agree_hover(event):
    agree_btn.config(bg="#45a049")
def agree_leave(event):
    agree_btn.config(bg="#4CAF50")
agree_btn.bind("<Enter>", agree_hover)
agree_btn.bind("<Leave>", agree_leave)
agree_btn.grid(row=0, column=0, padx=20)

# 不同意按钮（优化样式，增加hover效果）
disagree_btn = tk.Button(
    button_frame,
    text="不同意",
    width=15,
    height=2,
    bg="#f44336",
    fg="white",
    font=("微软雅黑", 12, "bold"),
    relief=tk.FLAT,
    command=on_disagree
)
# 按钮hover效果
def disagree_hover(event):
    disagree_btn.config(bg="#d32f2f")
def disagree_leave(event):
    disagree_btn.config(bg="#f44336")
disagree_btn.bind("<Enter>", disagree_hover)
disagree_btn.bind("<Leave>", disagree_leave)
disagree_btn.grid(row=0, column=1, padx=20)

if __name__ == "__main__":
    root.mainloop()  # 阻塞执行，直到窗口被销毁
    # 窗口销毁后，根据是否同意决定是否执行脚本
    run_opengalgame_script()