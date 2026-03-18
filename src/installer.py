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
                # 使用多个国内镜像源
                repo_urls = [
                    "https://github.com/OpenClaw/OpenClaw.git",
                    "https://gitee.com/mirrors/OpenClaw.git",
                    "https://gitcode.net/mirrors/OpenClaw/OpenClaw.git",
                    "https://codechina.csdn.net/mirrors/OpenClaw/OpenClaw.git"
                ]
                
                success = False
                for repo_url in repo_urls:
                    try:
                        print(f"{Fore.BLUE}尝试使用镜像源: {repo_url}{Style.RESET_ALL}")
                        subprocess.run(["git", "clone", repo_url, self.openclaw_dir], check=True)
                        success = True
                        break
                    except:
                        print(f"{Fore.YELLOW}⚠️ 镜像源 {repo_url} 拉取失败，尝试下一个...{Style.RESET_ALL}")
                        continue
                
                if not success:
                    print(f"{Fore.RED}❌ 所有镜像源都拉取失败，请检查网络连接或使用离线模式{Style.RESET_ALL}")
                    return False
            
            print(f"{Fore.GREEN}✅ 源码拉取成功{Style.RESET_ALL}")
            return True
        except Exception as e:
            print(f"{Fore.RED}❌ 源码拉取失败: {e}{Style.RESET_ALL}")
            return False
    
    def _check_npm(self):
        """检查 npm 是否安装"""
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
                print(f"{Fore.GREEN}✅ 检测到 npm: {result.stdout.strip()}{Style.RESET_ALL}")
                return True
            else:
                return False
        except Exception as e:
            print(f"{Fore.YELLOW}⚠️ 检测 npm 时出错: {e}{Style.RESET_ALL}")
            return False
    
    def _install_dependencies(self):
        """安装依赖"""
        print(f"{Fore.CYAN}安装依赖包...{Style.RESET_ALL}")
        
        # 检查 npm 是否安装
        if not self._check_npm():
            print(f"{Fore.RED}❌ 未找到 npm，请先安装 Node.js{Style.RESET_ALL}")
            return False
        
        # 检查 package.json 文件
        package_json = os.path.join(self.openclaw_dir, "package.json")
        if not os.path.exists(package_json):
            print(f"{Fore.RED}❌ 未找到 package.json 文件{Style.RESET_ALL}")
            return False
        
        # 优先使用国内 npm 镜像源
        mirrors = [
            "https://registry.npmmirror.com",    # 淘宝 npm 镜像（推荐）
            "https://registry.npm.taobao.org",   # 淘宝 npm 镜像
            "https://npm.aliyun.com",            # 阿里云 npm 镜像
            "https://mirrors.cloud.tencent.com/npm/",  # 腾讯云 npm 镜像
            "https://repo.huaweicloud.com/repository/npm/",  # 华为云 npm 镜像
            "https://registry.npmjs.org"         # 官方 npm 源（备用）
        ]
        
        for mirror in mirrors:
            try:
                print(f"{Fore.BLUE}使用镜像源: {mirror}{Style.RESET_ALL}")
                # 安装依赖（显示进度）
                cmd = f"npm install --registry {mirror}"
                print(f"{Fore.BLUE}执行命令: {cmd}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}正在安装依赖，请勿关闭窗口...{Style.RESET_ALL}")
                
                # 直接显示输出，不捕获，以便用户看到进度
                result = subprocess.run(
                    cmd, 
                    cwd=self.openclaw_dir, 
                    shell=True,
                    stdout=None,  # 直接显示输出
                    stderr=None   # 直接显示错误
                )
                
                if result.returncode == 0:
                    print(f"{Fore.GREEN}✅ 依赖安装成功{Style.RESET_ALL}")
                    return True
                else:
                    print(f"{Fore.YELLOW}⚠️ 镜像源 {mirror} 安装失败{Style.RESET_ALL}")
                    continue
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
        
        # 检查 npm 是否安装
        if not self._check_npm():
            print(f"{Fore.RED}❌ 未找到 npm，请先安装 Node.js{Style.RESET_ALL}")
            return False
        
        # 检查 package.json 中的脚本
        package_json = os.path.join(self.openclaw_dir, "package.json")
        if not os.path.exists(package_json):
            print(f"{Fore.RED}❌ 未找到 package.json 文件{Style.RESET_ALL}")
            return False
        
        # 启动服务
        print(f"{Fore.BLUE}启动 OpenClaw 服务...{Style.RESET_ALL}")
        try:
            # 启动服务（使用 npm start 命令）
            print(f"{Fore.CYAN}正在启动服务，请勿关闭窗口...{Style.RESET_ALL}")
            service_process = subprocess.Popen(
                "npm start", 
                cwd=self.openclaw_dir, 
                stdout=None,  # 直接显示输出
                stderr=None,  # 直接显示错误
                shell=True  # 在 Windows 上使用 shell=True 可能会更可靠
            )
            
            # 等待服务启动
            time.sleep(5)
            
            # 检查服务是否运行
            if service_process.poll() is not None:
                print(f"{Fore.RED}❌ 服务启动失败{Style.RESET_ALL}")
                # 打印错误信息
                stdout, stderr = service_process.communicate()
                if stderr:
                    print(f"{Fore.RED}错误信息: {stderr.decode('utf-8')}{Style.RESET_ALL}")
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
