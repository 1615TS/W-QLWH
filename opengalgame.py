import os
import subprocess
from error_popup import safe_show_error  # 导入通用错误弹窗

def run_exe():
    # 1. 获取当前Python脚本所在的绝对目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    current_file = __file__  # 当前出错文件路径
    
    # 2. 拼接SenrenBanka.exe的完整路径
    exe_path = os.path.join(script_dir, "SenrenBanka", "千恋＊万花","SenrenBanka.exe")
    
    try:
        # 3. 检查exe文件是否存在
        if not os.path.exists(exe_path):
            raise FileNotFoundError(f"未找到可执行文件：{exe_path}\n请检查：\n  1. SenrenBanka文件夹是否与Python脚本在同一目录\n  2. 文件夹内是否有SenrenBanka.exe文件")
        
        # 4. 运行exe文件
        print(f"正在启动：{exe_path}")
        subprocess.run(
            exe_path,
            shell=True,
            creationflags=0x08000000,  # Windows特有，隐藏cmd窗口
            check=True
        )
        
    except FileNotFoundError as e:
        safe_show_error(str(e), current_file)
    except subprocess.CalledProcessError as e:
        error_msg = f"运行exe时出错：{str(e)}"
        safe_show_error(error_msg, current_file)
    except Exception as e:
        error_msg = f"未知错误：{str(e)}"
        safe_show_error(error_msg, current_file)

if __name__ == "__main__":
    run_exe()