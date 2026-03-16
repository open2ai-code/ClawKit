#!/usr/bin/env python3
"""
Windows 打包脚本
使用 PyInstaller 打包为单文件 exe
"""

import os
import subprocess
import shutil
from datetime import datetime

class WindowsBuilder:
    def __init__(self):
        self.project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.src_dir = os.path.join(self.project_root, "src")
        self.dist_dir = os.path.join(self.project_root, "dist")
        self.version = "1.0"
    
    def build(self):
        """构建 Windows 版本"""
        print("开始构建 Windows 版本...")
        
        # 创建输出目录
        os.makedirs(self.dist_dir, exist_ok=True)
        
        # 安装依赖
        print("安装依赖...")
        subprocess.run(["pip", "install", "-r", "requirements.txt"], cwd=self.project_root, check=True)
        subprocess.run(["pip", "install", "pyinstaller"], check=True)
        
        # 打包
        print("打包应用...")
        build_command = [
            "pyinstaller",
            "--onefile",
            "--name", f"ClawKit_Win_v{self.version}",
            "--distpath", self.dist_dir,
            "--workpath", os.path.join(self.project_root, "build"),
            "--noconsole",  # 无控制台窗口
            os.path.join(self.src_dir, "clawkit.py")
        ]
        
        subprocess.run(build_command, check=True)
        
        # 清理临时文件
        build_dir = os.path.join(self.project_root, "build")
        spec_file = os.path.join(self.project_root, f"ClawKit_Win_v{self.version}.spec")
        
        if os.path.exists(build_dir):
            shutil.rmtree(build_dir)
        if os.path.exists(spec_file):
            os.remove(spec_file)
        
        print(f"构建完成！可执行文件位于: {os.path.join(self.dist_dir, f'ClawKit_Win_v{self.version}.exe')}")

if __name__ == "__main__":
    builder = WindowsBuilder()
    builder.build()
