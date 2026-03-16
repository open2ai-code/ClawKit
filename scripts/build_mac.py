#!/usr/bin/env python3
"""
macOS 打包脚本
使用 py2app 打包为 .app 应用
"""

import os
import subprocess
import shutil

class MacOSBuilder:
    def __init__(self):
        self.project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.src_dir = os.path.join(self.project_root, "src")
        self.dist_dir = os.path.join(self.project_root, "dist")
        self.version = "1.0"
    
    def build(self):
        """构建 macOS 版本"""
        print("开始构建 macOS 版本...")
        
        # 创建输出目录
        os.makedirs(self.dist_dir, exist_ok=True)
        
        # 安装依赖
        print("安装依赖...")
        subprocess.run(["pip", "install", "-r", "requirements.txt"], cwd=self.project_root, check=True)
        subprocess.run(["pip", "install", "py2app"], check=True)
        
        # 创建 setup.py
        setup_content = f"""
from setuptools import setup

APP = ['{os.path.join(self.src_dir, "clawkit.py")}']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': True,
    'packages': ['colorama', 'cryptography'],
    'plist': {
        'CFBundleName': 'ClawKit',
        'CFBundleVersion': '{self.version}',
        'CFBundleShortVersionString': '{self.version}',
        'NSHumanReadableCopyright': 'Copyright (c) 2026 ClawKit Team'
    }
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app']
)
"""
        
        setup_file = os.path.join(self.project_root, "setup.py")
        with open(setup_file, "w") as f:
            f.write(setup_content)
        
        # 打包
        print("打包应用...")
        subprocess.run(["python", "setup.py", "py2app"], cwd=self.project_root, check=True)
        
        # 重命名并移动到 dist 目录
        app_name = f"ClawKit_macOS_v{self.version}.app"
        built_app = os.path.join(self.project_root, "dist", "clawkit.app")
        target_app = os.path.join(self.dist_dir, app_name)
        
        if os.path.exists(target_app):
            shutil.rmtree(target_app)
        if os.path.exists(built_app):
            shutil.move(built_app, target_app)
        
        # 清理临时文件
        build_dir = os.path.join(self.project_root, "build")
        dist_temp = os.path.join(self.project_root, "dist")
        setup_file = os.path.join(self.project_root, "setup.py")
        
        if os.path.exists(build_dir):
            shutil.rmtree(build_dir)
        if os.path.exists(dist_temp):
            shutil.rmtree(dist_temp)
        if os.path.exists(setup_file):
            os.remove(setup_file)
        
        print(f"构建完成！应用位于: {target_app}")

if __name__ == "__main__":
    builder = MacOSBuilder()
    builder.build()
