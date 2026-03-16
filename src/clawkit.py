#!/usr/bin/env python3
"""
ClawKit - OpenClaw 一键安装工具
核心功能：系统检测、源码拉取、依赖安装、API配置、技能预装
"""

import os
import sys
import platform
import argparse
from colorama import init, Fore, Style

# 初始化 colorama
init(autoreset=True)

# 导入模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from system_check import SystemChecker
from installer import OpenClawInstaller
from api_config import APIConfigManager
from skills import SkillManager
from helper import Helper
from utils import Logger, ErrorHandler, VersionManager

def print_banner():
    """打印工具横幅"""
    version_manager = VersionManager()
    version_info = version_manager.get_version()
    banner = f"{Fore.GREEN}{Style.BRIGHT}\n╔══════════════════════════════════════════════════╗\n║                 {version_info}                  ║\n║          OpenClaw 一键安装工具                   ║\n║        让 0 基础用户轻松部署 OpenClaw            ║\n╚══════════════════════════════════════════════════╝{Style.RESET_ALL}\n    "
    print(banner)

def print_step(step_num, step_name):
    """打印步骤信息"""
    print(f"{Fore.CYAN}{Style.BRIGHT}[步骤 {step_num}] {step_name}{Style.RESET_ALL}")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='ClawKit - OpenClaw 一键安装工具')
    parser.add_argument('--silent', action='store_true', help='静默安装模式')
    parser.add_argument('--offline', action='store_true', help='离线安装模式')
    args = parser.parse_args()

    print_banner()
    
    # 步骤 1: 系统环境检测
    print_step(1, "系统环境检测")
    checker = SystemChecker()
    if not checker.check_system():
        print(f"{Fore.RED}❌ 系统环境检测失败，请修复后重试！{Style.RESET_ALL}")
        return 1
    
    # 步骤 2: 一键部署 OpenClaw
    print_step(2, "一键部署 OpenClaw")
    installer = OpenClawInstaller(offline=args.offline)
    if not installer.install():
        print(f"{Fore.RED}❌ OpenClaw 部署失败，请查看日志获取详细信息！{Style.RESET_ALL}")
        return 1
    
    # 步骤 3: API 密钥配置
    print_step(3, "API 密钥配置")
    api_manager = APIConfigManager()
    if not api_manager.configure_api():
        print(f"{Fore.YELLOW}⚠️ API 配置未完成，您可以稍后重新运行工具进行配置{Style.RESET_ALL}")
    
    # 步骤 4: 基础技能包预装
    print_step(4, "基础技能包预装")
    skill_manager = SkillManager()
    if not skill_manager.install_skills():
        print(f"{Fore.YELLOW}⚠️ 技能包安装未完成，您可以稍后重新运行工具进行安装{Style.RESET_ALL}")
    
    # 步骤 5: 部署验证
    print_step(5, "部署验证")
    if installer.verify_deployment():
        print(f"{Fore.GREEN}✅ OpenClaw 部署成功！{Style.RESET_ALL}")
        print(f"{Fore.GREEN}✅ 请访问 http://localhost:{installer.port} 开始使用{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}❌ 部署验证失败，请查看日志获取详细信息！{Style.RESET_ALL}")
        return 1
    
    # 显示售后信息
    print(f"{Fore.BLUE}{Style.BRIGHT}\n=========================================={Style.RESET_ALL}")
    print(f"{Fore.BLUE}🎉 ClawKit 安装完成！{Style.RESET_ALL}")
    print(f"{Fore.BLUE}如有问题，请联系售后：{Style.RESET_ALL}")
    print(f"{Fore.BLUE}微信：ClawKit-Support{Style.RESET_ALL}")
    print(f"{Fore.BLUE}{Style.BRIGHT}=========================================={Style.RESET_ALL}")
    
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print(f"{Fore.YELLOW}⚠️ 安装过程被用户中断{Style.RESET_ALL}")
        sys.exit(1)
    except Exception as e:
        error_handler = ErrorHandler()
        error_handler.handle_error(e)
        sys.exit(1)
