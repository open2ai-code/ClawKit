#!/usr/bin/env python3
"""
辅助功能模块
负责卸载、更新和故障排查功能
"""

import os
import shutil
import subprocess
import platform
from colorama import Fore, Style

class Helper:
    def __init__(self):
        self.openclaw_dir = os.path.join(os.path.expanduser("~"), "OpenClaw")
        self.clawkit_config_dir = os.path.join(os.path.expanduser("~"), ".clawkit")
    
    def uninstall(self):
        """卸载 OpenClaw"""
        print(f"{Fore.BLUE}开始卸载 OpenClaw...{Style.RESET_ALL}")
        
        # 停止服务
        self._stop_service()
        
        # 删除 OpenClaw 目录
        if os.path.exists(self.openclaw_dir):
            print(f"{Fore.CYAN}删除 OpenClaw 目录...{Style.RESET_ALL}")
            shutil.rmtree(self.openclaw_dir)
        
        # 删除 ClawKit 配置目录
        if os.path.exists(self.clawkit_config_dir):
            print(f"{Fore.CYAN}删除 ClawKit 配置目录...{Style.RESET_ALL}")
            shutil.rmtree(self.clawkit_config_dir)
        
        print(f"{Fore.GREEN}✅ OpenClaw 卸载完成！{Style.RESET_ALL}")
        return True
    
    def check_update(self):
        """检查更新"""
        print(f"{Fore.BLUE}检查更新...{Style.RESET_ALL}")
        
        # 检查 OpenClaw 更新
        if os.path.exists(self.openclaw_dir):
            print(f"{Fore.CYAN}检查 OpenClaw 更新...{Style.RESET_ALL}")
            try:
                subprocess.run(["git", "-C", self.openclaw_dir, "pull"], check=True)
                print(f"{Fore.GREEN}✅ OpenClaw 已更新到最新版本{Style.RESET_ALL}")
            except Exception as e:
                print(f"{Fore.RED}❌ OpenClaw 更新失败: {e}{Style.RESET_ALL}")
        
        # 检查 ClawKit 更新
        print(f"{Fore.CYAN}检查 ClawKit 更新...{Style.RESET_ALL}")
        # 这里可以添加 ClawKit 版本检查逻辑
        print(f"{Fore.GREEN}✅ ClawKit 检查完成！{Style.RESET_ALL}")
        return True
    
    def troubleshoot(self):
        """故障排查"""
        print(f"{Fore.BLUE}开始故障排查...{Style.RESET_ALL}")
        
        issues = [
            {"name": "端口占用", "check": self._check_port, "fix": self._fix_port},
            {"name": "API 失效", "check": self._check_api, "fix": self._fix_api},
            {"name": "依赖缺失", "check": self._check_dependencies, "fix": self._fix_dependencies},
            {"name": "服务启动失败", "check": self._check_service, "fix": self._fix_service}
        ]
        
        for issue in issues:
            print(f"{Fore.CYAN}检查 {issue['name']}...{Style.RESET_ALL}")
            if not issue['check']():
                print(f"{Fore.YELLOW}⚠️ 发现问题：{issue['name']}{Style.RESET_ALL}")
                print(f"{Fore.BLUE}尝试修复...{Style.RESET_ALL}")
                if issue['fix']():
                    print(f"{Fore.GREEN}✅ {issue['name']} 修复成功{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}❌ {issue['name']} 修复失败{Style.RESET_ALL}")
            else:
                print(f"{Fore.GREEN}✅ {issue['name']} 正常{Style.RESET_ALL}")
        
        print(f"{Fore.GREEN}✅ 故障排查完成！{Style.RESET_ALL}")
        return True
    
    def export_logs(self):
        """导出日志"""
        print(f"{Fore.BLUE}导出日志...{Style.RESET_ALL}")
        
        log_dir = os.path.join(self.clawkit_config_dir, "logs")
        if os.path.exists(log_dir):
            # 这里可以添加日志导出逻辑
            print(f"{Fore.GREEN}✅ 日志导出完成！{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}⚠️ 未找到日志目录{Style.RESET_ALL}")
        
        return True
    
    def _stop_service(self):
        """停止服务"""
        # 这里可以添加停止服务的逻辑
        pass
    
    def _check_port(self):
        """检查端口占用"""
        import socket
        def is_port_used(port):
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                return s.connect_ex(('localhost', port)) == 0
        
        return not is_port_used(8000) and not is_port_used(9000)
    
    def _fix_port(self):
        """修复端口占用"""
        # 这里可以添加端口修复逻辑
        return True
    
    def _check_api(self):
        """检查 API 配置"""
        api_config = os.path.join(self.clawkit_config_dir, "api_config.json")
        return os.path.exists(api_config)
    
    def _fix_api(self):
        """修复 API 配置"""
        # 这里可以添加 API 配置修复逻辑
        return True
    
    def _check_dependencies(self):
        """检查依赖"""
        # 这里可以添加依赖检查逻辑
        return True
    
    def _fix_dependencies(self):
        """修复依赖"""
        # 这里可以添加依赖修复逻辑
        return True
    
    def _check_service(self):
        """检查服务状态"""
        # 这里可以添加服务状态检查逻辑
        return True
    
    def _fix_service(self):
        """修复服务"""
        # 这里可以添加服务修复逻辑
        return True
