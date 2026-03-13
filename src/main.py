#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenClaw 龙虾一键安装助手
核心功能：一键完成 OpenClaw 的安装、环境检测、API 绑定、基础技能预装
支持 Windows/macOS/Linux 主流系统
"""

import os
import sys
import platform
import subprocess
import json
import time
import hashlib
from pathlib import Path

# 全局配置
CONFIG = {
    "openclaw_repo": "https://github.com/OpenClaw/OpenClaw.git",
    "python_min_version": (3, 8),
    "default_ports": [8000, 9000],
    "skill_packages": [
        "https://github.com/OpenClaw/skill-file-management.git",
        "https://github.com/OpenClaw/skill-text-generation.git",
        "https://github.com/OpenClaw/skill-data-statistics.git"
    ],
    "售后微信": "your_wechat_id_here"
}

class Color:
    """终端颜色输出"""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

def print_color(text, color=Color.RESET):
    """带颜色打印文本"""
    if platform.system() == "Windows":
        print(text)
    else:
        print(f"{color}{text}{Color.RESET}")

def get_system_info():
    """获取系统信息"""
    system = platform.system()
    release = platform.release()
    version = platform.version()
    machine = platform.machine()
    return system, release, version, machine

def check_python_version():
    """检查Python版本"""
    print_color("\n[1/5] 正在检测Python环境...", Color.BLUE)
    current_version = sys.version_info
    if current_version >= CONFIG["python_min_version"]:
        print_color(f"✅ Python版本符合要求: {current_version.major}.{current_version.minor}.{current_version.micro}", Color.GREEN)
        return True
    else:
        print_color(f"❌ Python版本过低，需要Python 3.8+，当前版本: {current_version.major}.{current_version.minor}.{current_version.micro}", Color.RED)
        return False

def check_ports():
    """检查端口占用情况"""
    print_color("\n[2/5] 正在检测端口占用...", Color.BLUE)
    used_ports = []
    for port in CONFIG["default_ports"]:
        if is_port_in_use(port):
            used_ports.append(port)
            print_color(f"⚠️  端口 {port} 已被占用", Color.YELLOW)
        else:
            print_color(f"✅ 端口 {port} 可用", Color.GREEN)
    return used_ports

def is_port_in_use(port):
    """检查端口是否被占用"""
    import socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(("localhost", port)) == 0

def install_python():
    """安装Python（跨平台）"""
    print_color("\n正在安装Python...", Color.BLUE)
    system = platform.system()
    if system == "Windows":
        # Windows平台安装逻辑
        print_color("请手动下载并安装Python 3.8+：https://www.python.org/downloads/windows/", Color.YELLOW)
    elif system == "Darwin":
        # macOS平台安装逻辑
        print_color("请使用Homebrew安装Python：brew install python@3.11", Color.YELLOW)
    elif system == "Linux":
        # Linux平台安装逻辑
        print_color("请使用apt安装Python：sudo apt update && sudo apt install python3.11 python3-pip", Color.YELLOW)
    else:
        print_color(f"不支持的操作系统：{system}", Color.RED)

def install_docker():
    """安装Docker（跨平台）"""
    print_color("\n正在安装Docker...", Color.BLUE)
    system = platform.system()
    if system == "Windows":
        print_color("请手动下载并安装Docker Desktop：https://www.docker.com/products/docker-desktop", Color.YELLOW)
    elif system == "Darwin":
        print_color("请手动下载并安装Docker Desktop：https://www.docker.com/products/docker-desktop", Color.YELLOW)
    elif system == "Linux":
        print_color("请按照官方文档安装Docker：https://docs.docker.com/engine/install/", Color.YELLOW)
    else:
        print_color(f"不支持的操作系统：{system}", Color.RED)

def clone_openclaw():
    """克隆OpenClaw仓库"""
    print_color("\n[3/5] 正在克隆OpenClaw仓库...", Color.BLUE)
    if os.path.exists("OpenClaw"):
        print_color("⚠️  OpenClaw目录已存在，将更新仓库", Color.YELLOW)
        subprocess.run(["git", "-C", "OpenClaw", "pull"], check=True)
    else:
        subprocess.run(["git", "clone", CONFIG["openclaw_repo"]], check=True)
    print_color("✅ OpenClaw仓库克隆完成", Color.GREEN)

def install_dependencies():
    """安装依赖包"""
    print_color("\n[4/5] 正在安装依赖包...", Color.BLUE)
    requirements_path = os.path.join("OpenClaw", "requirements.txt")
    if os.path.exists(requirements_path):
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", requirements_path], check=True)
        print_color("✅ 依赖包安装完成", Color.GREEN)
    else:
        print_color("❌ 未找到requirements.txt文件", Color.RED)

def configure_api_keys():
    """配置API密钥"""
    print_color("\n[5/5] 正在配置API密钥...", Color.BLUE)
    api_keys = {}
    # 支持的大模型
    models = ["OpenAI", "Kimi", "智谱"]
    for model in models:
        key = input(f"请输入{model}的API密钥（回车跳过）：").strip()
        if key:
            api_keys[model] = key
    # 保存API密钥到本地配置文件
    config_dir = Path.home() / ".openclaw"
    config_dir.mkdir(exist_ok=True)
    config_file = config_dir / "api_keys.json"
    with open(config_file, "w", encoding="utf-8") as f:
        json.dump(api_keys, f, ensure_ascii=False, indent=2)
    print_color("✅ API密钥配置完成", Color.GREEN)

def install_skill_packages():
    """安装基础技能包"""
    print_color("\n正在安装基础技能包...", Color.BLUE)
    skills_dir = Path("OpenClaw") / "skills"
    skills_dir.mkdir(exist_ok=True)
    for skill_url in CONFIG["skill_packages"]:
        skill_name = skill_url.split("/")[-1].replace(".git", "")
        skill_path = skills_dir / skill_name
        if skill_path.exists():
            print_color(f"⚠️  技能包 {skill_name} 已存在，将更新", Color.YELLOW)
            subprocess.run(["git", "-C", str(skill_path), "pull"], check=True)
        else:
            subprocess.run(["git", "clone", skill_url, str(skill_path)], check=True)
        print_color(f"✅ 技能包 {skill_name} 安装完成", Color.GREEN)

def verify_installation():
    """验证安装是否成功"""
    print_color("\n正在验证安装结果...", Color.BLUE)
    # 检查OpenClaw目录是否存在
    if os.path.exists("OpenClaw"):
        print_color("✅ OpenClaw目录存在", Color.GREEN)
    else:
        print_color("❌ OpenClaw目录不存在", Color.RED)
        return False
    # 检查依赖是否安装
    try:
        import openclaw
        print_color("✅ OpenClaw模块可导入", Color.GREEN)
    except ImportError:
        print_color("❌ OpenClaw模块无法导入", Color.RED)
        return False
    return True

def main():
    """主函数"""
    # 打印欢迎信息
    print_color("="*50, Color.BLUE)
    print_color("OpenClaw 龙虾一键安装助手", Color.GREEN)
    print_color(f"售后微信：{CONFIG['售后微信']}", Color.YELLOW)
    print_color("="*50, Color.BLUE)
    
    # 系统信息
    system, release, version, machine = get_system_info()
    print_color(f"\n当前系统：{system} {release} ({machine})")
    
    # 环境检测
    if not check_python_version():
        install_python()
        return
    
    # 端口检测
    used_ports = check_ports()
    if used_ports:
        print_color("\n⚠️  部分端口已被占用，安装后可能需要手动调整端口", Color.YELLOW)
    
    # 选择安装模式
    print_color("\n请选择安装模式：", Color.BLUE)
    print_color("1. 本地直装（推荐）", Color.GREEN)
    print_color("2. Docker容器安装", Color.BLUE)
    choice = input("请输入选择（1/2）：").strip()
    
    if choice == "1":
        # 本地直装
        clone_openclaw()
        install_dependencies()
    elif choice == "2":
        # Docker容器安装
        print_color("\n正在检查Docker环境...", Color.BLUE)
        try:
            subprocess.run(["docker", "--version"], check=True, capture_output=True, text=True)
            print_color("✅ Docker已安装", Color.GREEN)
        except subprocess.CalledProcessError:
            print_color("❌ Docker未安装", Color.RED)
            install_docker()
            return
        # 构建Docker镜像
        print_color("\n正在构建Docker镜像...", Color.BLUE)
        subprocess.run(["docker", "build", "-t", "openclaw", "."], check=True)
        print_color("✅ Docker镜像构建完成", Color.GREEN)
    else:
        print_color("❌ 无效选择", Color.RED)
        return
    
    # 配置API密钥
    configure_api_keys()
    
    # 安装技能包
    install_skill_packages()
    
    # 验证安装
    if verify_installation():
        print_color("\n🎉 OpenClaw 安装完成！", Color.GREEN)
        print_color("请运行以下命令启动OpenClaw：", Color.BLUE)
        print_color("cd OpenClaw && python main.py", Color.YELLOW)
    else:
        print_color("\n❌ OpenClaw 安装失败，请检查日志", Color.RED)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print_color(f"\n❌ 安装过程中出现错误：{e}", Color.RED)
        # 生成错误日志
        log_file = f"install_error_{int(time.time())}.log"
        with open(log_file, "w", encoding="utf-8") as f:
            f.write(f"错误时间：{time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"错误信息：{str(e)}\n")
            f.write(f"系统信息：{platform.platform()}\n")
            f.write(f"Python版本：{sys.version}\n")
        print_color(f"错误日志已保存到：{log_file}", Color.YELLOW)
        sys.exit(1)