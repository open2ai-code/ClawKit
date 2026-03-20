#!/usr/bin/env python3
"""
OpenClaw 安装器模块
负责 npm 安装和部署验证

OpenClaw 是一个 AI 智能体 Gateway 网关，支持 WhatsApp、Telegram、Discord、iMessage 等
默认端口: 18789
控制界面: http://127.0.0.1:18789/
配置文件: ~/.openclaw/openclaw.json
"""

import os
import sys
import subprocess
import time
import urllib.request
from colorama import Fore, Style

class OpenClawInstaller:
    def __init__(self):
        """初始化 OpenClaw 安装器"""
        self.default_port = 18789
        self.config_dir = os.path.join(os.path.expanduser("~"), ".openclaw")
        self.config_file = os.path.join(self.config_dir, "openclaw.json")
    
    def install(self):
        """安装 OpenClaw"""
        print(f"{Fore.BLUE}正在部署 OpenClaw AI 智能体 Gateway 网关...{Style.RESET_ALL}")
        print(f"{Fore.CYAN}OpenClaw 支持 WhatsApp、Telegram、Discord、iMessage 等渠道{Style.RESET_ALL}")
        
        # 使用 npm 安装
        if self._npm_install():
            # 提示配置信息
            self._show_config_info()
            print(f"{Fore.GREEN}✅ OpenClaw 部署完成！{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.RED}❌ OpenClaw 部署失败{Style.RESET_ALL}")
            return False
    
    def _show_config_info(self):
        """显示配置信息"""
        print(f"\n{Fore.CYAN}📝 配置信息:{Style.RESET_ALL}")
        print(f"{Fore.BLUE}默认端口: {self.default_port}{Style.RESET_ALL}")
        print(f"{Fore.BLUE}控制界面: http://127.0.0.1:{self.default_port}/ {Style.RESET_ALL}")
        print(f"{Fore.BLUE}配置文件: {self.config_file}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}⚠️  如果不进行配置，OpenClaw 将使用默认设置运行{Style.RESET_ALL}")
    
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
    
    def _npm_install(self):
        """通过 npm 安装 OpenClaw"""
        print(f"{Fore.CYAN}通过 npm 安装 OpenClaw...{Style.RESET_ALL}")
        
        # 检查 npm 是否安装
        if not self._check_npm():
            return False
        
        # 检查是否已经安装过 OpenClaw
        print(f"{Fore.CYAN}检查是否已安装 OpenClaw...{Style.RESET_ALL}")
        try:
            result = subprocess.run(
                "npm list -g openclaw", 
                shell=True, 
                capture_output=True, 
                text=True,
                encoding='utf-8',
                errors='ignore'
            )
            
            if result.stdout and "openclaw" in result.stdout:
                print(f"{Fore.GREEN}✅ OpenClaw 已安装，跳过安装步骤{Style.RESET_ALL}")
                return True
        except Exception as e:
            print(f"{Fore.YELLOW}⚠️ 检查 OpenClaw 安装状态时出错: {e}{Style.RESET_ALL}")
        
        try:
            # 使用多个国内 npm 镜像源
            mirrors = [
                "https://mirrors.cloud.tencent.com/npm/",  # 腾讯云 npm 镜像（优先）
                "https://registry.npmmirror.com",    # 淘宝 npm 镜像
                "https://registry.npm.taobao.org",   # 淘宝 npm 镜像
                "https://npm.aliyun.com",            # 阿里云 npm 镜像
                "https://repo.huaweicloud.com/repository/npm/",  # 华为云 npm 镜像
                "https://registry.npmjs.org"         # 官方 npm 源（备用）
            ]
            
            for mirror in mirrors:
                try:
                    print(f"{Fore.BLUE}使用镜像源: {mirror}{Style.RESET_ALL}")
                    # 全局安装 OpenClaw
                    cmd = f"npm install -g openclaw --registry {mirror}"
                    print(f"{Fore.BLUE}执行命令: {cmd}{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}正在安装 OpenClaw，请勿关闭窗口...{Style.RESET_ALL}")
                    
                    # 直接显示输出，不捕获，以便用户看到进度
                    result = subprocess.run(
                        cmd, 
                        shell=True,
                        stdout=None,  # 直接显示输出
                        stderr=None   # 直接显示错误
                    )
                    
                    if result.returncode == 0:
                        print(f"{Fore.GREEN}✅ OpenClaw npm 安装成功{Style.RESET_ALL}")
                        return True
                    else:
                        print(f"{Fore.YELLOW}⚠️ 镜像源 {mirror} 安装失败{Style.RESET_ALL}")
                        continue
                except Exception as e:
                    print(f"{Fore.YELLOW}⚠️ 镜像源 {mirror} 安装失败: {e}{Style.RESET_ALL}")
                    continue
            
            print(f"{Fore.RED}❌ OpenClaw npm 安装失败{Style.RESET_ALL}")
            return False
        except Exception as e:
            print(f"{Fore.RED}❌ npm 安装失败: {e}{Style.RESET_ALL}")
            return False
    
    def verify_deployment(self):
        """验证部署"""
        print(f"{Fore.CYAN}验证 OpenClaw 部署...{Style.RESET_ALL}")
        
        # 检查 npm 是否安装
        if not self._check_npm():
            print(f"{Fore.RED}❌ 未找到 npm，请先安装 Node.js{Style.RESET_ALL}")
            return False
        
        service_process = None
        
        # 检查是否全局安装了 OpenClaw
        try:
            # 使用正确的编码处理输出
            result = subprocess.run(
                "npm list -g openclaw", 
                shell=True, 
                capture_output=True, 
                text=True,
                encoding='utf-8',
                errors='ignore'
            )
            
            # 安全检查 result.stdout 是否存在
            if result.stdout and "openclaw" in result.stdout:
                # 全局安装的情况
                print(f"{Fore.GREEN}✅ 检测到全局安装的 OpenClaw{Style.RESET_ALL}")
                
                # 启动服务
                print(f"{Fore.BLUE}启动 OpenClaw 服务...{Style.RESET_ALL}")
                print(f"{Fore.CYAN}正在启动服务，请勿关闭窗口...{Style.RESET_ALL}")
                
                # 尝试使用全局命令启动
                service_process = None
                
                # 方法 1: 直接使用 openclaw 命令
                try:
                    print(f"{Fore.BLUE}尝试方法 1: 直接使用 openclaw 命令{Style.RESET_ALL}")
                    # 尝试不同的命令格式
                    commands = [
                        f"openclaw gateway --port {self.default_port} --allow-unconfigured",  # 在默认端口运行并允许未配置
                        "openclaw gateway --allow-unconfigured",  # 允许未配置运行
                        f"openclaw gateway --port {self.default_port} --force --allow-unconfigured",  # 强制在默认端口运行并允许未配置
                        "openclaw gateway --force --allow-unconfigured"  # 强制运行并允许未配置
                    ]
                    
                    for cmd in commands:
                        print(f"{Fore.BLUE}尝试命令: {cmd}{Style.RESET_ALL}")
                        service_process = subprocess.Popen(
                            cmd, 
                            shell=True, 
                            stdout=None,  # 直接显示输出
                            stderr=None   # 直接显示错误
                        )
                        # 等待一下，看看服务是否启动
                        time.sleep(3)
                        if service_process.poll() is None:
                            print(f"{Fore.GREEN}✅ 服务启动成功 (使用命令: {cmd}){Style.RESET_ALL}")
                            break
                        else:
                            print(f"{Fore.YELLOW}⚠️ 命令 {cmd} 失败，尝试下一个...{Style.RESET_ALL}")
                            service_process = None
                except Exception as e:
                    print(f"{Fore.YELLOW}⚠️ 方法 1 失败: {e}{Style.RESET_ALL}")
                
                # 方法 2: 查找 npm 全局安装路径
                if not service_process:
                    try:
                        print(f"{Fore.BLUE}尝试方法 2: 查找 npm 全局安装路径{Style.RESET_ALL}")
                        npm_prefix = subprocess.run(
                            "npm config get prefix", 
                            shell=True, 
                            capture_output=True, 
                            text=True
                        ).stdout.strip()
                        
                        # 根据操作系统确定可执行文件路径
                        if os.name == 'nt':  # Windows
                            openclaw_path = os.path.join(npm_prefix, "node_modules", ".bin", "openclaw.cmd")
                        else:  # macOS/Linux
                            openclaw_path = os.path.join(npm_prefix, "bin", "openclaw")
                        
                        # 尝试多个可能的路径
                        possible_paths = [
                            openclaw_path,
                            os.path.join(os.path.expanduser("~"), "AppData", "Roaming", "npm", "node_modules", ".bin", "openclaw.cmd"),  # Windows 常见路径
                            os.path.join(os.path.expanduser("~"), "AppData", "Roaming", "npm", "openclaw.cmd"),  # Windows 另一个常见路径
                            os.path.join(os.path.expanduser("~"), ".npm", "bin", "openclaw")  # 常见路径
                        ]
                        
                        found_path = None
                        for path in possible_paths:
                            print(f"{Fore.BLUE}检查路径: {path}{Style.RESET_ALL}")
                            if os.path.exists(path):
                                found_path = path
                                break
                        
                        if found_path:
                            print(f"{Fore.GREEN}✅ 找到 OpenClaw 可执行文件: {found_path}{Style.RESET_ALL}")
                            # 尝试不同的命令格式
                            commands = [
                                f"{found_path} gateway --port {self.default_port} --allow-unconfigured",  # 在默认端口运行并允许未配置
                                f"{found_path} gateway --allow-unconfigured",  # 允许未配置运行
                                f"{found_path} gateway --port {self.default_port} --force --allow-unconfigured",  # 强制在默认端口运行并允许未配置
                                f"{found_path} gateway --force --allow-unconfigured"  # 强制运行并允许未配置
                            ]
                            
                            for cmd in commands:
                                print(f"{Fore.BLUE}尝试命令: {cmd}{Style.RESET_ALL}")
                                service_process = subprocess.Popen(
                                    cmd, 
                                    shell=True, 
                                    stdout=None,
                                    stderr=None
                                )
                                # 等待一下，看看服务是否启动
                                time.sleep(3)
                                if service_process.poll() is None:
                                    print(f"{Fore.GREEN}✅ 服务启动成功 (使用命令: {cmd}){Style.RESET_ALL}")
                                    break
                                else:
                                    print(f"{Fore.YELLOW}⚠️ 命令 {cmd} 失败，尝试下一个...{Style.RESET_ALL}")
                                    service_process = None
                        else:
                            print(f"{Fore.YELLOW}⚠️ 未找到 OpenClaw 可执行文件，尝试方法 3...{Style.RESET_ALL}")
                    except Exception as e:
                        print(f"{Fore.YELLOW}⚠️ 方法 2 失败: {e}{Style.RESET_ALL}")
                
                # 方法 3: 使用 npx 运行
                if not service_process:
                    try:
                        print(f"{Fore.BLUE}尝试方法 3: 使用 npx 运行 OpenClaw{Style.RESET_ALL}")
                        # 尝试不同的命令格式
                        commands = [
                            f"npx openclaw gateway --port {self.default_port} --allow-unconfigured",  # 在默认端口运行并允许未配置
                            "npx openclaw gateway --allow-unconfigured",  # 允许未配置运行
                            f"npx openclaw gateway --port {self.default_port} --force --allow-unconfigured",  # 强制在默认端口运行并允许未配置
                            "npx openclaw gateway --force --allow-unconfigured"  # 强制运行并允许未配置
                        ]
                        
                        for cmd in commands:
                            print(f"{Fore.BLUE}尝试命令: {cmd}{Style.RESET_ALL}")
                            service_process = subprocess.Popen(
                                cmd, 
                                shell=True, 
                                stdout=None,
                                stderr=None
                            )
                            # 等待一下，看看服务是否启动
                            time.sleep(3)
                            if service_process.poll() is None:
                                print(f"{Fore.GREEN}✅ 服务启动成功 (使用命令: {cmd}){Style.RESET_ALL}")
                                break
                            else:
                                print(f"{Fore.YELLOW}⚠️ 命令 {cmd} 失败，尝试下一个...{Style.RESET_ALL}")
                                service_process = None
                    except Exception as e:
                        print(f"{Fore.RED}❌ 方法 3 失败: {e}{Style.RESET_ALL}")
                
                # 如果所有方法都失败
                if not service_process:
                    print(f"{Fore.RED}❌ 无法启动 OpenClaw 服务{Style.RESET_ALL}")
                    return False
            else:
                print(f"{Fore.RED}❌ 未检测到 OpenClaw 安装{Style.RESET_ALL}")
                return False
            
            # 等待服务启动
            print(f"{Fore.BLUE}等待服务启动...{Style.RESET_ALL}")
            time.sleep(10)  # 增加等待时间
            
            # 检查服务是否运行
            if service_process and service_process.poll() is not None:
                print(f"{Fore.RED}❌ 服务启动失败{Style.RESET_ALL}")
                # 尝试获取服务输出
                try:
                    stdout, stderr = service_process.communicate()
                    if stdout:
                        print(f"{Fore.YELLOW}服务输出: {stdout.decode('utf-8', errors='ignore')}{Style.RESET_ALL}")
                    if stderr:
                        print(f"{Fore.YELLOW}服务错误: {stderr.decode('utf-8', errors='ignore')}{Style.RESET_ALL}")
                except:
                    pass
                return False
            else:
                print(f"{Fore.GREEN}✅ 服务正在运行{Style.RESET_ALL}")
            
            # 验证页面访问（使用默认端口）
            print(f"{Fore.BLUE}验证页面访问 (端口 {self.default_port})...{Style.RESET_ALL}")
            try:
                response = urllib.request.urlopen(f"http://127.0.0.1:{self.default_port}", timeout=10)
                if response.getcode() == 200:
                    print(f"{Fore.GREEN}✅ 页面访问成功 (端口 {self.default_port}){Style.RESET_ALL}")
                    print(f"{Fore.GREEN}✅ OpenClaw 控制界面: http://127.0.0.1:{self.default_port}/{Style.RESET_ALL}")
                    # 关闭服务
                    if service_process:
                        service_process.terminate()
                    return True
                else:
                    print(f"{Fore.YELLOW}⚠️ 页面访问失败，状态码: {response.getcode()}{Style.RESET_ALL}")
            except Exception as e:
                print(f"{Fore.YELLOW}⚠️ 端口 {self.default_port} 访问失败: {e}{Style.RESET_ALL}")
            
            # 尝试其他端口
            ports_to_try = [8000, 8080, 3000, 4000, 5000, 18791]
            
            for port in ports_to_try:
                # 验证页面访问
                print(f"{Fore.BLUE}验证页面访问 (端口 {port})...{Style.RESET_ALL}")
                try:
                    response = urllib.request.urlopen(f"http://127.0.0.1:{port}", timeout=10)
                    if response.getcode() == 200:
                        print(f"{Fore.GREEN}✅ 页面访问成功 (端口 {port}){Style.RESET_ALL}")
                        print(f"{Fore.GREEN}✅ OpenClaw 控制界面: http://127.0.0.1:{port}/{Style.RESET_ALL}")
                        # 关闭服务
                        if service_process:
                            service_process.terminate()
                        return True
                    else:
                        print(f"{Fore.YELLOW}⚠️ 页面访问失败，状态码: {response.getcode()}{Style.RESET_ALL}")
                except Exception as e:
                    print(f"{Fore.YELLOW}⚠️ 端口 {port} 访问失败: {e}{Style.RESET_ALL}")
            
            # 所有端口都失败
            print(f"{Fore.RED}❌ 所有端口都无法访问{Style.RESET_ALL}")
            # 尝试获取服务输出
            try:
                if service_process:
                    service_process.terminate()
                    stdout, stderr = service_process.communicate()
                    if stdout:
                        print(f"{Fore.YELLOW}服务输出: {stdout.decode('utf-8', errors='ignore')}{Style.RESET_ALL}")
                    if stderr:
                        print(f"{Fore.YELLOW}服务错误: {stderr.decode('utf-8', errors='ignore')}{Style.RESET_ALL}")
            except:
                pass
            return False
                
        except Exception as e:
            print(f"{Fore.RED}❌ 验证失败: {e}{Style.RESET_ALL}")
            if service_process:
                service_process.terminate()
            return False
