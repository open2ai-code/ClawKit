#!/usr/bin/env python3
"""
系统环境检测模块
检测操作系统、Python、Git、端口等环境
"""

import os
import sys
import platform
import socket
import subprocess
from colorama import Fore, Style

class SystemChecker:
    def __init__(self):
        self.os_info = platform.system()
        self.os_version = platform.version()
        self.arch = platform.architecture()[0]
        self.port = 8000
    
    def check_system(self):
        """检查系统环境"""
        print(f"{Fore.BLUE}正在检测系统环境...{Style.RESET_ALL}")
        
        # 检查操作系统
        if not self._check_os():
            return False
        
        # 检查 Python
        if not self._check_python():
            return False
        
        # 检查 Git
        if not self._check_git():
            return False
        
        # 检查 npm
        if not self._check_npm():
            return False
        
        # 检查端口
        if not self._check_port():
            return False
        
        print(f"{Fore.GREEN}✅ 系统环境检测通过！{Style.RESET_ALL}")
        return True
    
    def _check_os(self):
        """检查操作系统"""
        print(f"{Fore.CYAN}检测操作系统: {self.os_info} {self.os_version} ({self.arch}){Style.RESET_ALL}")
        
        if self.os_info == "Windows":
            # 检查 Windows 版本
            if "10" not in self.os_version and "11" not in self.os_version:
                print(f"{Fore.RED}❌ 不支持的 Windows 版本，请使用 Windows 10/11{Style.RESET_ALL}")
                return False
            if self.arch != "64bit":
                print(f"{Fore.RED}❌ 不支持 32 位系统，请使用 64 位 Windows{Style.RESET_ALL}")
                return False
        
        elif self.os_info == "Darwin":
            # 检查 macOS 版本
            version = float(self.os_version.split('.')[0])
            if version < 10.15:
                print(f"{Fore.RED}❌ 不支持的 macOS 版本，请使用 macOS 10.15+{Style.RESET_ALL}")
                return False
        
        elif self.os_info == "Linux":
            # 检查 Ubuntu 版本
            try:
                output = subprocess.check_output(["lsb_release", "-a"], stderr=subprocess.STDOUT, text=True)
                if "Ubuntu" in output:
                    version = output.split("Release:")[-1].strip()
                    major_version = int(version.split('.')[0])
                    if major_version < 20:
                        print(f"{Fore.RED}❌ 不支持的 Ubuntu 版本，请使用 Ubuntu 20.04+{Style.RESET_ALL}")
                        return False
            except:
                pass
        
        else:
            print(f"{Fore.RED}❌ 不支持的操作系统: {self.os_info}{Style.RESET_ALL}")
            return False
        
        print(f"{Fore.GREEN}✅ 操作系统检测通过{Style.RESET_ALL}")
        return True
    
    def _check_python(self):
        """检查 Python"""
        print(f"{Fore.CYAN}检测 Python 版本...{Style.RESET_ALL}")
        
        if sys.version_info < (3, 8):
            print(f"{Fore.RED}❌ Python 版本过低，请安装 Python 3.8+{Style.RESET_ALL}")
            # 提示安装
            if self.os_info == "Windows":
                print(f"{Fore.YELLOW}⚠️ 正在为您下载 Python 3.8...{Style.RESET_ALL}")
                # 这里可以添加自动下载安装的代码
            else:
                print(f"{Fore.YELLOW}⚠️ 请运行以下命令安装 Python 3.8+:{Style.RESET_ALL}")
                if self.os_info == "Darwin":
                    print(f"{Fore.YELLOW}brew install python{Style.RESET_ALL}")
                else:
                    print(f"{Fore.YELLOW}sudo apt update && sudo apt install python3.8{Style.RESET_ALL}")
            return False
        
        print(f"{Fore.GREEN}✅ Python 版本检测通过 (Python {sys.version}){Style.RESET_ALL}")
        return True
    
    def _check_git(self):
        """检查 Git"""
        print(f"{Fore.CYAN}检测 Git 安装...{Style.RESET_ALL}")
        
        try:
            output = subprocess.check_output(["git", "--version"], stderr=subprocess.STDOUT, text=True)
            print(f"{Fore.GREEN}✅ Git 检测通过 ({output.strip()}){Style.RESET_ALL}")
            return True
        except:
            print(f"{Fore.YELLOW}⚠️ Git 未安装，正在尝试安装...{Style.RESET_ALL}")
            
            # 尝试安装 Git
            if self.os_info == "Windows":
                print(f"{Fore.YELLOW}⚠️ 请手动安装 Git: https://git-scm.com/download/win{Style.RESET_ALL}")
            elif self.os_info == "Darwin":
                try:
                    subprocess.run(["brew", "install", "git"], check=True)
                    print(f"{Fore.GREEN}✅ Git 安装成功{Style.RESET_ALL}")
                    return True
                except:
                    print(f"{Fore.RED}❌ Git 安装失败，请手动安装{Style.RESET_ALL}")
            else:
                try:
                    subprocess.run(["sudo", "apt", "update"], check=True)
                    subprocess.run(["sudo", "apt", "install", "-y", "git"], check=True)
                    print(f"{Fore.GREEN}✅ Git 安装成功{Style.RESET_ALL}")
                    return True
                except:
                    print(f"{Fore.RED}❌ Git 安装失败，请手动安装{Style.RESET_ALL}")
            
            return False
    
    def _check_npm(self):
        """检查 npm"""
        print(f"{Fore.CYAN}检测 npm 安装...{Style.RESET_ALL}")
        
        try:
            # 在 Windows 上使用 shell=True 可能更可靠
            result = subprocess.run(
                "npm --version", 
                shell=True, 
                capture_output=True, 
                text=True, 
                timeout=5
            )
            if result.returncode == 0 and result.stdout.strip():
                print(f"{Fore.GREEN}✅ npm 检测通过 (npm {result.stdout.strip()}){Style.RESET_ALL}")
                return True
            else:
                print(f"{Fore.YELLOW}⚠️ npm 未安装，正在尝试安装...{Style.RESET_ALL}")
                
                # 尝试安装 Node.js (包含 npm)
                if self.os_info == "Windows":
                    print(f"{Fore.YELLOW}⚠️ 请手动安装 Node.js: https://nodejs.org/en/download/{Style.RESET_ALL}")
                elif self.os_info == "Darwin":
                    try:
                        subprocess.run(["brew", "install", "node"], check=True)
                        print(f"{Fore.GREEN}✅ Node.js 安装成功{Style.RESET_ALL}")
                        return True
                    except:
                        print(f"{Fore.RED}❌ Node.js 安装失败，请手动安装{Style.RESET_ALL}")
                else:
                    try:
                        subprocess.run(["sudo", "apt", "update"], check=True)
                        subprocess.run(["sudo", "apt", "install", "-y", "nodejs", "npm"], check=True)
                        print(f"{Fore.GREEN}✅ Node.js 安装成功{Style.RESET_ALL}")
                        return True
                    except:
                        print(f"{Fore.RED}❌ Node.js 安装失败，请手动安装{Style.RESET_ALL}")
                
                return False
        except Exception as e:
            print(f"{Fore.YELLOW}⚠️ 检测 npm 时出错: {e}{Style.RESET_ALL}")
            return False
    
    def _check_port(self):
        """检查端口占用"""
        print(f"{Fore.CYAN}检测端口占用...{Style.RESET_ALL}")
        
        def is_port_used(port):
            """检查端口是否被占用"""
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                return s.connect_ex(('localhost', port)) == 0
        
        # 检查默认端口 8000
        if is_port_used(8000):
            print(f"{Fore.YELLOW}⚠️ 端口 8000 已被占用，尝试使用端口 9000...{Style.RESET_ALL}")
            if is_port_used(9000):
                # 尝试随机端口
                for port in range(8001, 9000):
                    if not is_port_used(port):
                        self.port = port
                        print(f"{Fore.GREEN}✅ 找到可用端口: {port}{Style.RESET_ALL}")
                        return True
                print(f"{Fore.RED}❌ 未找到可用端口，请关闭占用端口的程序{Style.RESET_ALL}")
                return False
            else:
                self.port = 9000
                print(f"{Fore.GREEN}✅ 使用端口 9000{Style.RESET_ALL}")
                return True
        else:
            print(f"{Fore.GREEN}✅ 端口 8000 可用{Style.RESET_ALL}")
            return True
