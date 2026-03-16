#!/usr/bin/env python3
"""
OpenClaw 安装器模块
负责源码拉取、依赖安装和部署验证
"""

import os
import sys
import subprocess
import time
import urllib.request
from colorama import Fore, Style

class OpenClawInstaller:
    def __init__(self, offline=False):
        self.offline = offline
        self.openclaw_dir = os.path.join(os.path.expanduser("~"), "OpenClaw")
        self.port = 8000
    
    def install(self):
        """安装 OpenClaw"""
        print(f"{Fore.BLUE}正在部署 OpenClaw...{Style.RESET_ALL}")
        
        # 拉取源码
        if not self._pull_source_code():
            return False
        
        # 安装依赖
        if not self._install_dependencies():
            return False
        
        # 配置端口
        self._configure_port()
        
        print(f"{Fore.GREEN}✅ OpenClaw 部署完成！{Style.RESET_ALL}")
        return True
    
    def _pull_source_code(self):
        """拉取 OpenClaw 源码"""
        print(f"{Fore.CYAN}拉取 OpenClaw 源码...{Style.RESET_ALL}")
        
        if self.offline:
            print(f"{Fore.YELLOW}⚠️ 离线模式：请确保已下载 OpenClaw 源码包{Style.RESET_ALL}")
            # 这里可以添加离线包解压逻辑
            return True
        
        # 克隆仓库
        try:
            if os.path.exists(self.openclaw_dir):
                print(f"{Fore.YELLOW}⚠️ OpenClaw 目录已存在，更新源码...{Style.RESET_ALL}")
                subprocess.run(["git", "-C", self.openclaw_dir, "pull"], check=True)
            else:
                print(f"{Fore.BLUE}克隆 OpenClaw 仓库...{Style.RESET_ALL}")
                subprocess.run(["git", "clone", "https://github.com/OpenClaw/OpenClaw.git", self.openclaw_dir], check=True)
            print(f"{Fore.GREEN}✅ 源码拉取成功{Style.RESET_ALL}")
            return True
        except Exception as e:
            print(f"{Fore.RED}❌ 源码拉取失败: {e}{Style.RESET_ALL}")
            return False
    
    def _install_dependencies(self):
        """安装依赖"""
        print(f"{Fore.CYAN}安装依赖包...{Style.RESET_ALL}")
        
        requirements_file = os.path.join(self.openclaw_dir, "requirements.txt")
        if not os.path.exists(requirements_file):
            print(f"{Fore.RED}❌ 未找到 requirements.txt 文件{Style.RESET_ALL}")
            return False
        
        # 使用国内镜像源
        mirrors = [
            "https://pypi.tuna.tsinghua.edu.cn/simple",
            "https://mirrors.aliyun.com/pypi/simple",
            "https://pypi.org/simple"
        ]
        
        for mirror in mirrors:
            try:
                print(f"{Fore.BLUE}使用镜像源: {mirror}{Style.RESET_ALL}")
                subprocess.run([
                    sys.executable, "-m", "pip", "install", 
                    "-r", requirements_file,
                    "-i", mirror,
                    "--upgrade"
                ], check=True)
                print(f"{Fore.GREEN}✅ 依赖安装成功{Style.RESET_ALL}")
                return True
            except Exception as e:
                print(f"{Fore.YELLOW}⚠️ 镜像源 {mirror} 安装失败: {e}{Style.RESET_ALL}")
                continue
        
        print(f"{Fore.RED}❌ 依赖安装失败，请检查网络连接{Style.RESET_ALL}")
        return False
    
    def _configure_port(self):
        """配置端口"""
        # 这里可以添加端口配置逻辑
        pass
    
    def verify_deployment(self):
        """验证部署"""
        print(f"{Fore.CYAN}验证 OpenClaw 部署...{Style.RESET_ALL}")
        
        # 启动服务
        print(f"{Fore.BLUE}启动 OpenClaw 服务...{Style.RESET_ALL}")
        try:
            # 启动服务（这里需要根据 OpenClaw 的实际启动命令调整）
            service_process = subprocess.Popen([
                sys.executable, os.path.join(self.openclaw_dir, "app.py"),
                "--port", str(self.port)
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            
            # 等待服务启动
            time.sleep(5)
            
            # 检查服务是否运行
            if service_process.poll() is not None:
                print(f"{Fore.RED}❌ 服务启动失败{Style.RESET_ALL}")
                return False
            
            # 验证页面访问
            print(f"{Fore.BLUE}验证页面访问...{Style.RESET_ALL}")
            try:
                response = urllib.request.urlopen(f"http://localhost:{self.port}", timeout=10)
                if response.getcode() == 200:
                    print(f"{Fore.GREEN}✅ 页面访问成功{Style.RESET_ALL}")
                    # 关闭服务
                    service_process.terminate()
                    return True
                else:
                    print(f"{Fore.RED}❌ 页面访问失败，状态码: {response.getcode()}{Style.RESET_ALL}")
                    service_process.terminate()
                    return False
            except Exception as e:
                print(f"{Fore.RED}❌ 页面访问失败: {e}{Style.RESET_ALL}")
                service_process.terminate()
                return False
                
        except Exception as e:
            print(f"{Fore.RED}❌ 验证失败: {e}{Style.RESET_ALL}")
            return False
