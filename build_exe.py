import os
import subprocess
import sys
import shutil

def check_pyinstaller():
    """检查是否安装了 PyInstaller"""
    try:
        subprocess.check_call([sys.executable, "-m", "PyInstaller", "--version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except subprocess.CalledProcessError:
        return False
    except FileNotFoundError:
        return False

def install_pyinstaller():
    """安装 PyInstaller"""
    print("正在安装 PyInstaller...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("PyInstaller 安装成功！")
    except subprocess.CalledProcessError:
        print("PyInstaller 安装失败，请手动运行: pip install pyinstaller")
        sys.exit(1)

def build_exe():
    """构建 EXE 文件"""
    script_name = "DeskClock.py"
    if not os.path.exists(script_name):
        print(f"错误: 找不到文件 {script_name}")
        return

    # PyInstaller 参数
    # -D: 生成目录 (one-directory)，比单文件 (-F) 更稳定，尤其是在 Windows Store Python 环境下
    # -w: 不显示控制台窗口 (GUI 应用)
    # --clean: 清理缓存
    # --name: 指定生成的可执行文件名
    # --hidden-import: 强制打包 win32 相关模块
    args = [
        sys.executable, "-m", "PyInstaller",
        "-D",
        "-w",
        "--clean",
        "--noconfirm",
        "--name", "DeskClock",
        "--hidden-import", "win32api",
        "--hidden-import", "win32con",
        "--hidden-import", "win32gui",
        "--hidden-import", "pywintypes",
        "--hidden-import", "pythoncom",
        script_name
    ]

    print(f"开始构建 {script_name}...")
    try:
        subprocess.check_call(args)
        print("\n构建成功！")
        
        # 输出文件路径
        dist_dir = os.path.join(os.getcwd(), "dist")
        exe_path = os.path.join(dist_dir, "DeskClock", "DeskClock.exe")
        
        if os.path.exists(exe_path):
            print(f"可执行文件位于: {exe_path}")
            
            # 可选：将 exe 移动到当前目录
            # target_path = os.path.join(os.getcwd(), "DeskClock.exe")
            # shutil.copy(exe_path, target_path)
            # print(f"已复制到项目根目录: {target_path}")
        else:
            print("警告: 未能在 dist 目录找到生成的 exe 文件")
            
    except subprocess.CalledProcessError:
        print("\n构建失败！请检查错误信息。")

def main():
    if not check_pyinstaller():
        print("未检测到 PyInstaller。")
        install_pyinstaller()
    
    build_exe()

if __name__ == "__main__":
    main()
