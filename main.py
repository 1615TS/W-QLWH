import os
from error_popup import safe_show_error  # 导入通用错误弹窗

def rename_same_dir_file(old_filename, new_filename):
    """
    修改与当前Python脚本同目录下的指定文件名称
    
    参数:
        old_filename: 原文件名（需包含扩展名，如 "test.txt"）
        new_filename: 新文件名（需包含扩展名，如 "new_test.txt"）
    """
    # 获取当前Python脚本所在的目录路径
    script_dir = os.path.dirname(os.path.abspath(__file__))
    current_file = __file__  # 当前出错文件路径
    
    # 拼接原文件和新文件的完整路径（确保在同一目录下）
    old_file_path = os.path.join(script_dir, old_filename)
    new_file_path = os.path.join(script_dir, new_filename)
    
    try:
        # 检查原文件是否存在
        if not os.path.exists(old_file_path):
            error_msg = f"文件 '{old_filename}' 不存在于当前目录！"
            safe_show_error(error_msg, current_file)
            return
        
        # 执行重命名操作
        os.rename(old_file_path, new_file_path)
        # 成功提示（也可改为弹窗，可选）
        tk.messagebox.showinfo("成功", f"文件 '{old_filename}' 已重命名为 '{new_filename}'")
    
    except PermissionError:
        error_msg = f"没有权限修改文件 '{old_filename}'，请检查文件是否被占用或权限设置"
        safe_show_error(error_msg, current_file)
    except FileExistsError:
        error_msg = f"新文件名 '{new_filename}' 已存在，无法重命名"
        safe_show_error(error_msg, current_file)
    except Exception as e:
        error_msg = f"重命名失败，未知错误：{str(e)}"
        safe_show_error(error_msg, current_file)

# 主程序入口
if __name__ == "__main__":
    # ========== 你只需要修改这里的文件名 ==========
    original_name = "glagame.jpg"
    new_name = "glagame.png"
    # =============================================
    
    # 调用重命名函数
    rename_same_dir_file(original_name, new_name)