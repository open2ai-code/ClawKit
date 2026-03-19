#!/usr/bin/env python3
"""
测试脚本，用于单独测试 OpenClaw 安装器模块
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from installer import OpenClawInstaller
from colorama import init, Fore, Style

# 初始化 colorama
init(autoreset=True)

def test_installer():
    """测试 OpenClaw 安装器模块"""
    print(f"{Fore.BLUE}开始测试 OpenClaw 安装器模块...{Style.RESET_ALL}")
    
    # 创建安装器实例
    installer = OpenClawInstaller()
    
    # 测试 npm 安装
    print(f"\n{Fore.CYAN}测试 1: npm 安装{Style.RESET_ALL}")
    try:
        success = installer._npm_install()
        if success:
            print(f"{Fore.GREEN}✅ npm 安装测试通过{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}❌ npm 安装测试失败{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}❌ npm 安装测试失败: {e}{Style.RESET_ALL}")
    
    # 测试部署验证
    print(f"\n{Fore.CYAN}测试 2: 部署验证{Style.RESET_ALL}")
    try:
        success = installer.verify_deployment()
        if success:
            print(f"{Fore.GREEN}✅ 部署验证测试通过{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}❌ 部署验证测试失败{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}❌ 部署验证测试失败: {e}{Style.RESET_ALL}")
    
    print(f"\n{Fore.BLUE}测试完成！{Style.RESET_ALL}")

if __name__ == "__main__":
    test_installer()
